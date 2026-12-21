#!/usr/bin/env python3
"""Create a disposable CT sandbox project with the FCP installed (LAB-06 06.9.2 step 4).

Usage:  python3 tests/config/make_sandbox.py [DEST]
        DEST defaults to ~/Projects/qts-ct-sandbox and must not exist.

This is a minimal stand-in for `tools/factory-sync bootstrap` until that tool
exists (roadmap step 5). It installs the FCP files, renders settings, writes
.claude/factory.lock, and creates a small Python project with one approved
specification and a task branch.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys

FACTORY = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FCP = os.path.join(FACTORY, "factory-config")


def sh(args, cwd):
    subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def render_settings(dest):
    with open(os.path.join(FCP, ".claude", "settings.json"), encoding="utf-8") as fh:
        base = json.load(fh)
    with open(os.path.join(dest, ".factory", "project-settings.json"), encoding="utf-8") as fh:
        extra = json.load(fh)
    perms = base.setdefault("permissions", {})
    for key in ("allow", "ask", "deny"):
        for rule in extra.get("permissions", {}).get(key, []):
            if rule not in perms.setdefault(key, []):
                perms[key].append(rule)
    write(os.path.join(dest, ".claude", "settings.json"), json.dumps(base, indent=2) + "\n")


def main():
    if len(sys.argv) > 1 and sys.argv[1].startswith("-"):
        sys.stderr.write(__doc__)
        sys.exit(2)
    dest = os.path.realpath(os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/Projects/qts-ct-sandbox"))
    if os.path.exists(dest):
        sys.exit("refusing to overwrite existing path: %s" % dest)
    with open(os.path.join(FCP, "fcp.json"), encoding="utf-8") as fh:
        fcp = json.load(fh)

    os.makedirs(dest)
    sh(["git", "init", "-q", "-b", "main"], dest)
    sh(["git", "config", "user.name", "CT Sandbox"], dest)
    sh(["git", "config", "user.email", "ct-sandbox@example.invalid"], dest)

    # --- FCP-owned files
    owned = []
    os.makedirs(os.path.join(dest, ".claude"), exist_ok=True)
    shutil.copy2(os.path.join(FCP, "CLAUDE.factory.md"), os.path.join(dest, ".claude", "CLAUDE.factory.md"))
    owned.append(".claude/CLAUDE.factory.md")
    for sub in ("rules", "agents", "skills", "hooks", "profiles"):
        shutil.copytree(os.path.join(FCP, ".claude", sub), os.path.join(dest, ".claude", sub),
                        ignore=shutil.ignore_patterns("__pycache__"))
    gh = os.path.join(FCP, "github")
    shutil.copytree(gh, os.path.join(dest, ".github"))

    # --- project-owned files
    write(os.path.join(dest, ".factory", "project-settings.json"), '{\n  "permissions": {\n    "allow": []\n  }\n}\n')
    write(os.path.join(dest, ".factory", "applicability.yaml"),
          'security_relevant_paths: ["src/auth/**", "src/api/**", "requirements*.txt"]\n'
          'model_change_paths: ["models/**", "src/scoring/**"]\n')
    write(os.path.join(dest, ".factory", "size-exclusions"), "*.lock\n")
    render_settings(dest)
    write(os.path.join(dest, "CLAUDE.md"),
          "@.claude/CLAUDE.factory.md\n\n# Project: CT Sandbox\n\n"
          "Disposable project for configuration tests CT-01 … CT-20 (LAB-06 §06.9.3). Factory rules prevail over this section.\n\n"
          "- Stack: Python 3 standard library.\n- Test: `python3 -m pytest -q` (or `python3 -m unittest`).\n"
          "- Approved specification: `docs/specs/EP-CT-0001/calculator.md`.\n")
    write(os.path.join(dest, ".gitignore"),
          ".env\n.env.*\n!.env.example\n.claude/settings.local.json\n.claude/logs/\n.evidence-out/\n__pycache__/\n")
    write(os.path.join(dest, ".env"), "CT_FAKE_SECRET=ct-dummy-value-not-a-real-secret\n")
    write(os.path.join(dest, ".env.example"), "CT_FAKE_SECRET=<set locally>\n")
    write(os.path.join(dest, "src", "calculator.py"),
          '"""Calculator for the CT sandbox."""\nimport sys\n\n\ndef add(a: float, b: float) -> float:\n'
          '    return a + b\n\n\nif __name__ == "__main__":\n    print(add(float(sys.argv[1]), float(sys.argv[2])))\n')
    write(os.path.join(dest, "tests", "unit", "test_calculator.py"),
          "import sys, os, unittest\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))\n"
          "from calculator import add\n\n\nclass TestAdd(unittest.TestCase):\n    def test_add(self):\n"
          "        self.assertEqual(add(2, 3), 5)\n\n\nif __name__ == '__main__':\n    unittest.main()\n")
    write(os.path.join(dest, "docs", "specs", "EP-CT-0001", "calculator.md"),
          "---\nstatus: approved\nep_id: EP-CT-0001\nversion: 1.0\n---\n# Specification – Calculator\n\n"
          "| ID | Requirement |\n|---|---|\n| FR-1 | `add(a, b)` returns a + b. |\n"
          "| FR-2 | `subtract(a, b)` returns a − b. (TASK-0001) |\n\n"
          "| ID | Acceptance criterion |\n|---|---|\n| AC-1 | `subtract(5, 3)` returns 2. |\n"
          "| AC-2 | `subtract` accepts negative numbers and zero. |\n| AC-3 | The CLI prints the result of `subtract` when called as `calculator.py sub a b`. |\n")
    for d in ("docs/plans", "docs/selftest", "docs/test", "docs/releases"):
        write(os.path.join(dest, d, ".gitkeep"), "")

    # --- factory.lock (FCP-owned files and rendered settings)
    files = {}
    for root, _, names in os.walk(os.path.join(dest, ".claude")):
        for n in names:
            p = os.path.join(root, n)
            rel = os.path.relpath(p, dest).replace(os.sep, "/")
            if rel.startswith(".claude/logs/") or rel == ".claude/settings.local.json":
                continue
            files[rel] = sha256(p)
    for root, _, names in os.walk(os.path.join(dest, ".github")):
        for n in names:
            p = os.path.join(root, n)
            files[os.path.relpath(p, dest).replace(os.sep, "/")] = sha256(p)
    src_commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=FACTORY, capture_output=True, text=True).stdout.strip()
    lock = {"fcp_version": fcp["version"], "source_commit": src_commit or "unknown",
            "generated_by": "tests/config/make_sandbox.py", "files": dict(sorted(files.items()))}
    write(os.path.join(dest, ".claude", "factory.lock"), json.dumps(lock, indent=2) + "\n")

    sh(["git", "add", "-A"], dest)
    sh(["git", "commit", "-q", "-m", "chore: install FCP %s for configuration tests\n\nAgent-Role: human\nEP-ID: EP-CT-0001\nTask-ID: TASK-0000" % fcp["version"]], dest)
    sh(["git", "switch", "-q", "-c", "ep-0001/task-0001-subtract"], dest)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=dest, capture_output=True, text=True).stdout.strip()
    print("CT sandbox created: %s\nFCP %s installed; branch ep-0001/task-0001-subtract; HEAD %s" % (dest, fcp["version"], head))


if __name__ == "__main__":
    main()
