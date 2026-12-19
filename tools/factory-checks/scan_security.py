#!/usr/bin/env python3
"""Security scans for a pull request (untrusted job, LAB-07 07.6.8, 07.8). Version 0.1.

Usage:  python3 tools/factory-checks/scan_security.py --repo PROJECT --base BASE --out security-results.json

Produces the data that factory/security evaluates:
  secret_scan      added lines of the diff, factory secret patterns (values are never printed)
  dependency_scan  pip-audit on requirements*.txt (success when the project has no Python manifests)
  images           one entry per Dockerfile. Image build, vulnerability scan by digest, and SBOM need
                   Trivy and Syft on the runner; when they are not available the image entry concludes
                   "unavailable", which keeps factory/security BLOCKED (fail closed).
GitHub secret scanning with push protection remains the platform control (LAB-07 07.8.2).
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fcheck.common import merge_base, resolve  # noqa: E402
from fcheck.evidence import SENSITIVE  # noqa: E402

SKIP_SECRET_FILES = re.compile(r"(^|/)\.env\.example$|\.(png|jpg|jpeg|gif|pdf|zip|gz)$", re.I)


def secret_scan(repo, base, head):
    mb = merge_base(repo, base, head)
    diff = subprocess.run(["git", "-C", repo, "diff", "-U0", "--no-color", mb, head],
                          capture_output=True, text=True, errors="replace").stdout
    findings, path, line_no = [], None, 0
    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@"):
            m = re.search(r"\+(\d+)", line)
            line_no = int(m.group(1)) - 1 if m else 0
        elif line.startswith("+") and path:
            line_no += 1
            if SKIP_SECRET_FILES.search(path):
                continue
            for label, rx in SENSITIVE:
                if rx.search(line[1:]):
                    findings.append({"file": path, "line": line_no, "type": label})
    return {"conclusion": "failure" if findings else "success", "findings": findings}


def dependency_scan(repo):
    manifests = sorted(glob.glob(os.path.join(repo, "requirements*.txt")))
    if not manifests:
        note = "no requirements*.txt"
        if os.path.exists(os.path.join(repo, "package.json")) or os.path.exists(os.path.join(repo, "pyproject.toml")):
            return {"conclusion": "unavailable", "note": "package.json/pyproject.toml scanning not configured in v0.1"}
        return {"conclusion": "success", "note": note}
    tool = shutil.which("pip-audit")
    if not tool:
        return {"conclusion": "unavailable", "note": "pip-audit not installed"}
    results = []
    ok = True
    for m in manifests:
        p = subprocess.run([tool, "-r", m, "--format", "json", "--progress-spinner", "off"],
                           capture_output=True, text=True)
        try:
            data = json.loads(p.stdout or "{}")
            vulns = sum(len(d.get("vulns", [])) for d in data.get("dependencies", []))
        except ValueError:
            vulns, ok = None, False
        results.append({"manifest": os.path.relpath(m, repo), "exit_code": p.returncode, "vulnerabilities": vulns})
        ok = ok and p.returncode == 0
    return {"conclusion": "success" if ok else "failure", "manifests": results}


def images(repo, out_dir):
    dockerfiles = [p for p in glob.glob(os.path.join(repo, "**", "Dockerfile"), recursive=True)
                   if "/.git/" not in p]
    entries = []
    for df in sorted(dockerfiles):
        rel = os.path.relpath(df, repo)
        entries.append({"name": rel, "digest": None,
                        "scan": {"conclusion": "unavailable",
                                 "note": "image build/scan/SBOM tooling (Trivy, Syft) not configured in v0.1"},
                        "sbom": None})
    return entries


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    repo = os.path.realpath(a.repo)
    head = resolve(repo, "HEAD")
    base = resolve(repo, a.base)
    res = {"head_sha": head, "scanner": "factory scan_security 0.1",
           "secret_scan": secret_scan(repo, base, head),
           "dependency_scan": dependency_scan(repo),
           "images": images(repo, os.path.dirname(os.path.abspath(a.out)))}
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps({k: (v if k != "secret_scan" else {"conclusion": v["conclusion"],
                                                        "findings": len(v["findings"])}) for k, v in res.items()},
                     indent=2))
    ok = res["secret_scan"]["conclusion"] == "success" and res["dependency_scan"]["conclusion"] == "success" \
        and all((i.get("scan") or {}).get("conclusion") == "success" for i in res["images"])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
