#!/usr/bin/env python3
"""Run the project's declared CI jobs and write a results file (untrusted job, LAB-07 07.6.7).

Usage:  python3 tools/factory-checks/run_ci_jobs.py --repo PROJECT --ci-config BASE_CI_YAML --out ci-results.json

The job list comes from `.factory/ci.yaml` of the base branch (pass it with
--ci-config) so that a pull request cannot drop jobs. This script executes
pull-request code; the gatekeeper treats its output only as data and checks
that it names the head SHA and every required job.

.factory/ci.yaml:
  jobs:
    - name: lint
      command: ruff check .
    - name: unit
      command: python3 -m pytest -q tests/unit
  required: [lint, unit]
"""
import argparse
import json
import os
import subprocess
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fcheck.common import load_yaml, resolve  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--ci-config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--timeout", type=int, default=1800)
    a = ap.parse_args()
    repo = os.path.realpath(a.repo)
    with open(a.ci_config, encoding="utf-8") as fh:
        cfg = load_yaml(fh.read(), "ci.yaml") or {}
    results = {"head_sha": resolve(repo, "HEAD"), "jobs": []}
    for job in cfg.get("jobs", []):
        start = time.time()
        try:
            p = subprocess.run(job["command"], shell=True, cwd=repo, capture_output=True, text=True,
                               timeout=a.timeout)
            code, out = p.returncode, (p.stdout + p.stderr)[-4000:]
        except subprocess.TimeoutExpired:
            code, out = -1, "timeout"
        results["jobs"].append({"name": job["name"], "command": job["command"], "exit_code": code,
                                "conclusion": "success" if code == 0 else "failure",
                                "duration_s": round(time.time() - start, 1), "output_tail": out})
        print("%-12s %s" % (job["name"], "success" if code == 0 else "FAILURE (exit %s)" % code))
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2)
    return 0 if all(j["conclusion"] == "success" for j in results["jobs"]) else 1


if __name__ == "__main__":
    sys.exit(main())
