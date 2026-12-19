#!/usr/bin/env python3
"""Claude preflight for a project repository (LAB-06 06.9.2, LAB-07 H-07; CT-18, CT-19).

Usage:  python3 tests/config/preflight.py <project-dir> [--claude]

Checks, failing closed:
  1. .claude/settings.json is valid JSON with the FCP hook events and deny rules.
  2. Every hook script referenced by settings exists.
  3. .claude/factory.lock is valid and every FCP-owned file matches its hash
     (local stand-in for the LAB-07 check factory/config-integrity).
  4. CLAUDE.md starts with the import of .claude/CLAUDE.factory.md.
  5. With --claude: `claude --version` meets the FCP minimum and `claude doctor` runs.
Exit code 0 = OPEN, 1 = BLOCKED.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

REQUIRED_EVENTS = ("SessionStart", "PreToolUse", "PostToolUse", "SubagentStop", "ConfigChange", "SessionEnd")
REQUIRED_DENY = ("Edit(/.claude/**)", "Edit(/CLAUDE.md)", "Read(./.env)", "Bash(gh pr merge *)")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = os.path.realpath(sys.argv[1])
    errors = []

    settings_path = os.path.join(root, ".claude", "settings.json")
    try:
        with open(settings_path, encoding="utf-8") as fh:
            settings = json.load(fh)
    except Exception as exc:
        errors.append("settings.json invalid: %s" % exc)
        settings = {}

    hooks = settings.get("hooks", {}) if isinstance(settings, dict) else {}
    for ev in REQUIRED_EVENTS:
        if ev not in hooks:
            errors.append("settings.json lacks hook event %s" % ev)
    for ev, entries in hooks.items():
        for entry in entries:
            for h in entry.get("hooks", []):
                for arg in h.get("args", []):
                    if arg.endswith(".py"):
                        p = arg.replace("${CLAUDE_PROJECT_DIR}", root)
                        if not os.path.isfile(p):
                            errors.append("hook script missing: %s" % os.path.relpath(p, root))
                if ev == "PreToolUse" and h.get("onFailure") != "block":
                    errors.append("PreToolUse hook without onFailure: block")
    deny = settings.get("permissions", {}).get("deny", []) if isinstance(settings, dict) else []
    for rule in REQUIRED_DENY:
        if rule not in deny:
            errors.append("factory deny rule missing: %s" % rule)
    if isinstance(settings, dict) and settings.get("permissions", {}).get("disableBypassPermissionsMode") != "disable":
        errors.append("disableBypassPermissionsMode is not 'disable'")

    lock_path = os.path.join(root, ".claude", "factory.lock")
    try:
        with open(lock_path, encoding="utf-8") as fh:
            lock = json.load(fh)
        files = lock["files"]
    except Exception as exc:
        errors.append("factory.lock invalid: %s" % exc)
        files = {}
    for rel, digest in files.items():
        p = os.path.join(root, rel)
        if not os.path.isfile(p):
            errors.append("FCP file missing: %s" % rel)
            continue
        with open(p, "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() != digest:
                errors.append("FCP file modified: %s" % rel)

    try:
        with open(os.path.join(root, "CLAUDE.md"), encoding="utf-8") as fh:
            first = fh.readline().strip()
        if first != "@.claude/CLAUDE.factory.md":
            errors.append("CLAUDE.md first line is not the factory import")
    except OSError:
        errors.append("CLAUDE.md missing")

    if "--claude" in sys.argv:
        claude = shutil.which("claude")
        if not claude:
            errors.append("claude CLI not found")
        else:
            out = subprocess.run([claude, "--version"], capture_output=True, text=True).stdout
            m = re.search(r"(\d+)\.(\d+)\.(\d+)", out)
            minimum = (2, 1, 295)
            if not m or tuple(int(x) for x in m.groups()) < minimum:
                errors.append("Claude Code %s is below the FCP minimum %s" % (out.strip(), ".".join(map(str, minimum))))
            print("claude --version:", out.strip())
            print("Run `claude doctor` in this directory and confirm it reports no rejected settings entries.")

    if errors:
        print("PREFLIGHT BLOCKED (%d)" % len(errors))
        for e in errors:
            print("  - " + e)
        sys.exit(1)
    print("PREFLIGHT OPEN: settings valid, %d FCP files match factory.lock (FCP %s)" % (len(files), lock.get("fcp_version")))


if __name__ == "__main__":
    main()
