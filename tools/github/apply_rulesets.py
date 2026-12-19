#!/usr/bin/env python3
"""Create or update the LAB-07 rulesets on a project repository (07.4.3, 07.4.3A, 07.4.4).

Usage (as the Human Owner, with `gh auth login` done):
  python3 tools/github/apply_rulesets.py --repo OWNER/REPO --stage bootstrap|protect [--dry-run]
  python3 tools/github/apply_rulesets.py --repo OWNER/REPO --only R-MAIN,R-EVID [--dry-run]

Stages (LAB-09 B4, B6, B7). GitHub accepts an App as bypass actor only once the App is
installed on the repository, so each stage names only the Apps installed by then:
  bootstrap  (B4) R-MAIN without required status checks; R-SRC with ID-SYNC; R-TAG
  protect    (B6, after installing ID-QA) R-EVID, R-EVID-LOCK, R-MAIN with the seven required checks
  agents     (B7, after installing ID-DEV) R-SRC with ID-DEV and ID-SYNC

App IDs come from tools/factory-checks/policy.json (dev/qa/sync_identity.app_id).
Order matters during onboarding (LAB-09 B4-B6): apply R-SRC, R-EVID, R-EVID-LOCK, R-TAG first;
apply R-MAIN only after the seven checks have completed once on the onboarding verification PR.
"""
import argparse
import glob
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POLICY = os.path.join(HERE, "..", "factory-checks", "policy.json")


def render(template, policy):
    ids = {"{{DEV_APP_ID}}": policy["dev_identity"].get("app_id"),
           "{{QA_APP_ID}}": policy["qa_identity"].get("app_id"),
           "{{SYNC_APP_ID}}": policy["sync_identity"].get("app_id")}
    for actor in template.get("bypass_actors", []):
        if isinstance(actor.get("actor_id"), str):
            value = ids.get(actor["actor_id"])
            if not isinstance(value, int):
                raise SystemExit("policy.json has no app_id for %s (create the GitHub Apps first)" % actor["actor_id"])
            actor["actor_id"] = value
    return template


def gh(args, payload=None):
    p = subprocess.run(["gh", "api"] + args + (["--input", "-"] if payload is not None else []),
                       input=json.dumps(payload) if payload is not None else None, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit("gh api %s failed: %s\n%s" % (" ".join(args), p.stderr.strip(), p.stdout.strip()))
    return json.loads(p.stdout or "null")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--only")
    ap.add_argument("--stage", choices=["bootstrap", "protect", "agents"])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    with open(POLICY, encoding="utf-8") as fh:
        policy = json.load(fh)
    stages = {"bootstrap": {"R-MAIN", "R-SRC", "R-TAG"}, "protect": {"R-EVID", "R-EVID-LOCK", "R-MAIN"},
              "agents": {"R-SRC"}}
    if a.stage and a.only:
        ap.error("use --stage or --only, not both")
    wanted = set(a.only.split(",")) if a.only else stages.get(a.stage)
    templates = sorted(glob.glob(os.path.join(HERE, "rulesets", "*.json")))
    existing = {} if a.dry_run else {r["name"]: r["id"] for r in gh(["repos/%s/rulesets" % a.repo])}
    for path in templates:
        name = os.path.basename(path)[:-5]
        if wanted and name not in wanted:
            continue
        with open(path, encoding="utf-8") as fh:
            body = render(json.load(fh), policy)
        if name == "R-MAIN" and a.stage == "bootstrap":
            body["rules"] = [r for r in body["rules"] if r["type"] != "required_status_checks"]
        if name == "R-SRC" and a.stage == "bootstrap":
            dev = policy["dev_identity"]["app_id"]
            body["bypass_actors"] = [b for b in body["bypass_actors"] if b.get("actor_id") != dev]
        if a.dry_run:
            print("== %s\n%s" % (name, json.dumps(body, indent=2)))
            continue
        if name in existing:
            gh(["--method", "PUT", "repos/%s/rulesets/%d" % (a.repo, existing[name])], body)
            print("updated %s" % name)
        else:
            gh(["--method", "POST", "repos/%s/rulesets" % a.repo], body)
            print("created %s" % name)


if __name__ == "__main__":
    sys.exit(main())
