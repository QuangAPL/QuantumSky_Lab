#!/usr/bin/env python3
"""Mint a short-lived GitHub App installation token for one repository (LAB-07 07.3.6).

Usage:
  python3 tools/github/app_token.py --identity dev|qa|sync --key PATH.pem --repo OWNER/REPO
Prints the token (valid for one hour) on stdout. The private key is read locally and never sent;
only a 9-minute RS256 JWT signed with `openssl` is sent to api.github.com.
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
POLICY = os.path.join(HERE, "..", "factory-checks", "policy.json")
API = "https://api.github.com"


def b64url(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=")


def make_jwt(app_id, key_path, now=None):
    now = int(now or time.time())
    header = b64url(json.dumps({"alg": "RS256", "typ": "JWT"}, separators=(",", ":")).encode())
    payload = b64url(json.dumps({"iat": now - 60, "exp": now + 540, "iss": str(app_id)}, separators=(",", ":")).encode())
    signing_input = header + b"." + payload
    p = subprocess.run(["openssl", "dgst", "-sha256", "-sign", key_path], input=signing_input, capture_output=True)
    if p.returncode != 0 or not p.stdout:
        raise SystemExit("cannot sign with the private key: %s" % p.stderr.decode(errors="replace").strip())
    return (signing_input + b"." + b64url(p.stdout)).decode()


def call(method, path, token, body=None):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
                                          "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "qtslab-app-token"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as exc:
        raise SystemExit("GitHub API %s %s: %s %s" % (method, path, exc.code, exc.read().decode(errors="replace")[:300]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--identity", choices=["dev", "qa", "sync"], required=True)
    ap.add_argument("--key", required=True)
    ap.add_argument("--repo", required=True)
    a = ap.parse_args()
    with open(POLICY, encoding="utf-8") as fh:
        app_id = json.load(fh)["%s_identity" % a.identity].get("app_id")
    if not isinstance(app_id, int):
        raise SystemExit("policy.json has no app_id for %s" % a.identity)
    jwt = make_jwt(app_id, os.path.expanduser(a.key))
    installation = call("GET", "/repos/%s/installation" % a.repo, jwt)
    token = call("POST", "/app/installations/%d/access_tokens" % installation["id"], jwt,
                 {"repositories": [a.repo.split("/", 1)[1]]})
    print(token["token"])


if __name__ == "__main__":
    sys.exit(main())
