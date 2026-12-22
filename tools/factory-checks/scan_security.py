#!/usr/bin/env python3
"""Security scans for a pull request (untrusted job, LAB-07 07.6.8, 07.8). Version 0.1.

Usage:  python3 tools/factory-checks/scan_security.py --repo PROJECT --base BASE --out security-results.json

Produces the data that factory/security evaluates:
  secret_scan      added lines of the diff, factory secret patterns (values are never printed)
  dependency_scan  pip-audit on requirements*.txt (success when the project has no Python manifests)
  images           one entry per Dockerfile: docker build, Trivy vulnerability scan of the built image
                   (identified by its image ID), and an SPDX SBOM from Syft written next to the results
                   file. Missing tools or a failed build give "unavailable"/"failure", which keeps
                   factory/security BLOCKED (fail closed).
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
    """Scan added lines file by file. File names come from a -z listing, so quoted names (non-ASCII,
    '"', backslash) are scanned too; --text scans files git would call binary (SEC-FCP-0.2.1 Y-03)."""
    mb = merge_base(repo, base, head)
    names = subprocess.run(["git", "-C", repo, "diff", "--name-only", "--no-renames", "--diff-filter=AMCRT", "-z",
                            mb, head], capture_output=True, text=True, errors="replace").stdout
    findings = []
    for path in [p for p in names.split("\x00") if p]:
        if SKIP_SECRET_FILES.search(path):
            continue
        diff = subprocess.run(["git", "-C", repo, "diff", "-U0", "--no-color", "--text", "--no-ext-diff",
                               "--no-textconv", mb, head, "--", ":(literal)" + path],
                              capture_output=True, text=True, errors="replace").stdout
        line_no = 0
        for line in diff.splitlines():
            if line.startswith(("+++ ", "--- ")):
                continue
            if line.startswith("@@"):
                m = re.search(r"\+(\d+)", line)
                line_no = int(m.group(1)) - 1 if m else 0
            elif line.startswith("+"):
                line_no += 1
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


def _run(args, cwd=None, timeout=1800):
    try:
        p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except (OSError, subprocess.TimeoutExpired) as exc:
        return -1, "", str(exc)


def images(repo, out_dir, head):
    """Build every Dockerfile, scan the image by ID with Trivy, and write an SPDX SBOM with Syft."""
    dockerfiles = sorted(p for p in glob.glob(os.path.join(repo, "**", "Dockerfile"), recursive=True)
                         if "/.git/" not in p and "/.factory-tools/" not in p)
    missing = [t for t in ("docker", "trivy", "syft") if not shutil.which(t)]
    entries = []
    for df in dockerfiles:
        rel = os.path.relpath(df, repo)
        slug = re.sub(r"[^a-z0-9]+", "-", os.path.dirname(rel).lower()).strip("-") or "root"
        entry = {"name": rel, "digest": None, "scan": {"conclusion": "unavailable"}, "sbom": None}
        entries.append(entry)
        if missing:
            entry["scan"]["note"] = "tools not installed: %s" % ", ".join(missing)
            continue
        tag = "qts-scan/%s:%s" % (slug, head[:12])
        code, _, err = _run(["docker", "build", "-q", "-f", df, "-t", tag, os.path.dirname(df)])
        if code != 0:
            entry["scan"] = {"conclusion": "failure", "note": "image build failed: %s" % err.strip()[-300:]}
            continue
        code, out, _ = _run(["docker", "image", "inspect", "--format", "{{.Id}}", tag])
        entry["digest"] = out.strip() if code == 0 else None
        code, out, err = _run(["trivy", "image", "--quiet", "--scanners", "vuln", "--format", "json", tag])
        counts = {}
        try:
            for res in json.loads(out).get("Results") or []:
                for v in res.get("Vulnerabilities") or []:
                    sev = str(v.get("Severity", "UNKNOWN")).lower()
                    counts[sev] = counts.get(sev, 0) + 1
            entry["scan"] = {"conclusion": "success" if code == 0 else "failure", "counts": counts,
                             "tool": "trivy"}
        except ValueError:
            entry["scan"] = {"conclusion": "failure", "note": "trivy output unreadable: %s" % err.strip()[-300:]}
        sbom = "sbom-%s.spdx.json" % slug
        code, _, err = _run(["syft", tag, "-o", "spdx-json=%s" % os.path.join(out_dir, sbom)])
        entry["sbom"] = sbom if code == 0 and os.path.isfile(os.path.join(out_dir, sbom)) else None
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
    res = {"head_sha": head, "scanner": "factory scan_security 0.2",
           "secret_scan": secret_scan(repo, base, head),
           "dependency_scan": dependency_scan(repo),
           "images": images(repo, os.path.dirname(os.path.abspath(a.out)), head)}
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
