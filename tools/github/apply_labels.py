#!/usr/bin/env python3
"""Create the LAB-04 state labels, work-item type labels, and gate labels in a repository (LAB-06 H-08).

Usage (as the Human Owner):  python3 tools/github/apply_labels.py --repo OWNER/REPO
Reads factory-config/github/labels.yml and adds: ep-authorized (AP-0, applied only by the Human Owner),
security-review-required, model-change. Existing labels are updated, never deleted.
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "factory-checks"))
from fcheck.common import load_yaml  # noqa: E402

EXTRA = [
    {"name": "ep-authorized", "description": "AP-0: EP authorized by the Human Owner (only the Human Owner applies it)", "color": "0E8A16"},
    {"name": "security-review-required", "description": "Adds the security review requirement (QG-06)", "color": "B60205"},
    {"name": "model-change", "description": "Adds model validation (QG-05M)", "color": "5319E7"},
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    a = ap.parse_args()
    with open(os.path.join(HERE, "..", "..", "factory-config", "github", "labels.yml"), encoding="utf-8") as fh:
        labels = load_yaml(fh.read(), "labels.yml") + EXTRA
    for lab in labels:
        color = lab.get("color") or ("FBCA04" if lab["name"].startswith("state:") else "C5DEF5")
        p = subprocess.run(["gh", "label", "create", lab["name"], "--repo", a.repo, "--force",
                            "--description", lab.get("description", ""), "--color", color],
                           capture_output=True, text=True)
        print(("ok   " if p.returncode == 0 else "FAIL ") + lab["name"] + ("" if p.returncode == 0 else ": " + p.stderr.strip()))


if __name__ == "__main__":
    main()
