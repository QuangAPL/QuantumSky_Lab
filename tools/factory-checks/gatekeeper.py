#!/usr/bin/env python3
"""QuantumSky_Lab gatekeeper - evaluates required status checks (LAB-07 07.6).

Usage:
  python3 tools/factory-checks/gatekeeper.py CHECK [CHECK ...] --repo PROJECT --base BASE --head SHA
        [--pr pr.json] [--factory FACTORY_REPO] [--evidence-ref factory/evidence]
        [--ci-results ci-results.json] [--security-results security-results.json]
        [--policy policy.json] [--json out.json] [--summary out.md]

CHECK is a check name (factory/pr-hygiene, ..., factory/config-integrity) or "all".
Exit code: 0 when every requested check is OPEN, 1 when any is BLOCKED.

The gatekeeper runs only trusted factory code. Project content (PR body, files,
results of untrusted jobs) is read as data. In GitHub Actions (roadmap step 6)
a wrapper builds pr.json from the event and the API and maps OPEN to the
conclusion `success` and BLOCKED to `failure`.
"""
import argparse
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fcheck import checks  # noqa: E402
from fcheck.common import InputError, load_json_file, load_policy, resolve  # noqa: E402

FACTORY_ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("checks", nargs="+")
    ap.add_argument("--repo", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--head", required=True)
    ap.add_argument("--pr")
    ap.add_argument("--factory", default=FACTORY_ROOT)
    ap.add_argument("--evidence-ref", default="factory/evidence")
    ap.add_argument("--ci-results")
    ap.add_argument("--security-results")
    ap.add_argument("--policy")
    ap.add_argument("--job-result", action="append", default=[], metavar="JOB=CONCLUSION",
                    help="conclusion of an untrusted job as recorded by the CI platform, e.g. ci-run=success")
    ap.add_argument("--json")
    ap.add_argument("--summary")
    a = ap.parse_args(argv)

    names = list(checks.CHECKS) if a.checks == ["all"] else a.checks
    unknown = [n for n in names if n not in checks.CHECKS]
    if unknown:
        ap.error("unknown check(s): %s" % ", ".join(unknown))

    repo = os.path.realpath(a.repo)
    results = []
    try:
        policy = load_policy(a.policy)
        head = resolve(repo, a.head)
        base = resolve(repo, a.base)
        pr = load_json_file(a.pr, "PR context") if a.pr else None
        ctx = checks.Context(repo, base, head, pr=pr, factory=os.path.realpath(a.factory),
                             evidence_ref=a.evidence_ref, ci_results=a.ci_results,
                             security_results=a.security_results, policy=policy,
                             job_results=dict(j.split("=", 1) for j in a.job_result if "=" in j))
        for n in names:
            results.append(checks.run(n, ctx))
    except (InputError, OSError, ValueError) as exc:
        for n in names:
            r = checks.Result(n, a.head, [])
            r.miss("gatekeeper input error: %s" % exc)
            results.append(r)

    text = "\n\n".join(r.summary() for r in results) + "\n"
    print(text)
    if a.summary:
        with open(a.summary, "w", encoding="utf-8") as fh:
            fh.write(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(text)
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump([r.to_dict() for r in results], fh, indent=2)
    return 0 if all(r.decision == "OPEN" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
