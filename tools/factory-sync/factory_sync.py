#!/usr/bin/env python3
"""factory-sync - distribute the FCP to project repositories (LAB-06 06.2.5, LAB-09 09.5-09.6).

Commands:
  bootstrap PROJECT --name NAME [--owner LOGIN] [--commit]
      Create the project template (README, CLAUDE.md, .gitignore, .factory/*, docs/, CODEOWNERS).
      No FCP files: those come with `adopt` (LAB-09 B3 vs B5).
  adopt PROJECT [--fcp REF] [--commit]
      Install a released FCP into a project that has none: factory-owned files,
      generated settings, factory.lock. Keeps project files; ensures the CLAUDE.md import.
  upgrade PROJECT [--fcp REF] [--commit]
      Move a project to another released FCP: replace factory-owned files, remove
      obsolete ones, regenerate settings, rewrite factory.lock.
  verify PROJECT
      Run factory/config-integrity against the project's HEAD.
  render-settings PROJECT
      Regenerate .claude/settings.json from the pinned FCP and .factory/project-settings.json.
  publish-evidence PROJECT --run-id ID [--from .evidence-out] [--branch factory/evidence]
      Validate and publish QA evidence as one append-only commit authored by the QA identity.

--fcp REF is a commit of this factory repository (default HEAD); it must contain a
released FCP unless --allow-unreleased is given (tests only). With --commit, the
change is committed on a new branch `factory/fcp-<version>` (adopt/upgrade) or
`main` (bootstrap). Pushing and opening pull requests as ID-SYNC is roadmap step 6.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
FACTORY_ROOT = os.path.realpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(FACTORY_ROOT, "tools", "factory-checks"))
from fcheck import checks, evidence as ev  # noqa: E402
from fcheck.common import InputError, SHA_RE, load_json_text, load_policy, load_yaml, resolve  # noqa: E402
from fcheck.fcp import (GENERATED_SETTINGS, IMPORT_LINE, LOCK_PATH, FCPRelease, check_project_settings,  # noqa: E402
                        lock_bytes, make_lock, render_settings, settings_bytes)

MAX_FILE = 5 * 1024 * 1024
MAX_TOTAL = 20 * 1024 * 1024


def die(msg):
    sys.stderr.write("factory-sync: %s\n" % msg)
    sys.exit(1)


def git(repo, *args, env=None, check=True):
    p = subprocess.run(["git", "-C", repo] + list(args), capture_output=True, text=True,
                       env=dict(os.environ, **(env or {})))
    if check and p.returncode != 0:
        die("git %s: %s" % (" ".join(args[:2]), p.stderr.strip()))
    return p.stdout.strip()


def write(path, data, mode=None):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data if isinstance(data, bytes) else data.encode("utf-8"))
    if mode:
        os.chmod(path, mode)


def load_release(ref, allow_unreleased):
    try:
        rel = FCPRelease(FACTORY_ROOT, ref)
    except InputError as exc:
        die(str(exc))
    if not rel.released and not allow_unreleased:
        die("FCP %s at %s is not a released version" % (rel.version, rel.commit[:12]))
    return rel


def read_json(path, what):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as exc:
        die("%s: %s" % (what, exc))


# ------------------------------------------------------------------ bootstrap

PROJECT_CLAUDE = """{imp}

# Project: {name}

Factory rules (imported above) prevail over this section. This section may strengthen them, never weaken them.

## Context
<!-- What the product is, who uses it, and the approved Project Charter: docs/charter/ -->

## Technology stack
<!-- Languages, frameworks, container images, external services -->

## Commands
<!-- Build, lint, type check, test, and API contract test commands; keep in sync with .factory/ci.yaml -->

## Project rules
<!-- P-01, P-02, ... in .claude/rules/ -->
"""

TEMPLATE_FILES = {
    ".gitignore": ".env\n.env.*\n!.env.example\n.claude/settings.local.json\n.claude/logs/\n.evidence-out/\n"
                  "__pycache__/\n*.pyc\n.DS_Store\n",
    ".factory/applicability.yaml": "# Governed (CODEOWNERS). Read from the base branch by the gatekeeper.\n"
                                   "security_relevant_paths: [\"src/auth/**\", \"src/api/**\", \"infra/**\", "
                                   "\"Dockerfile\", \"**/Dockerfile\", \"requirements*.txt\", \"pyproject.toml\"]\n"
                                   "model_change_paths: [\"models/**\", \"features/**\", \"src/scoring/**\", "
                                   "\"config/thresholds/**\"]\n"
                                   "image_block_severities: [critical, high]\n",
    ".factory/project-settings.json": "{\n  \"permissions\": {\n    \"allow\": []\n  }\n}\n",
    ".factory/size-exclusions": "# Governed. Paths excluded from the PR size rule (LAB-07 07.5.5).\n"
                                "*.lock\npackage-lock.json\npoetry.lock\nuv.lock\n",
    # F-10b (pilot deviation D-02): the runner has no project tools, and a new project has no code or tests.
    ".factory/ci.yaml": "# Governed. Jobs run by factory/ci; the job list is read from the base branch.\n"
                        "# The first job installs pinned tools; lint and format cover src and tests only;\n"
                        "# typecheck and unit pass while the project has no Python files or tests yet.\n"
                        "jobs:\n"
                        "  - name: tools\n    command: python3 -m pip install --quiet ruff==0.17.8 mypy==2.5.0 "
                        "pytest==9.2.0\n"
                        "  - name: lint\n    command: python3 -m ruff check src tests\n"
                        "  - name: format\n    command: python3 -m ruff format --check src tests\n"
                        "  - name: typecheck\n    command: if find src -name '*.py' | grep -q .; then python3 -m mypy "
                        "src; else echo \"no Python files in src yet\"; fi\n"
                        "  - name: unit\n    command: python3 -m pytest -q tests/unit; rc=$?; if [ \"$rc\" -eq 5 ]; "
                        "then echo \"no tests yet\"; exit 0; fi; exit $rc\n"
                        "required: [tools, lint, format, typecheck, unit]\n",
}
TEMPLATE_DIRS = ("docs/charter", "docs/onboarding", "docs/specs", "docs/architecture", "docs/adr", "docs/plans",
                 "docs/selftest", "docs/test", "docs/releases", "docs/governance", "src", "tests/unit")


def cmd_bootstrap(a):
    proj = os.path.realpath(a.project)
    if os.path.exists(os.path.join(proj, LOCK_PATH)):
        die("project already has a factory.lock")
    os.makedirs(proj, exist_ok=True)
    if not os.path.isdir(os.path.join(proj, ".git")):
        git(proj, "init", "-q", "-b", "main")
    policy = load_policy()
    owner = a.owner or policy["human_owner"]
    created = []

    def put(rel, text):
        p = os.path.join(proj, rel)
        if not os.path.exists(p):
            write(p, text)
            created.append(rel)
    put("README.md", "# %s\n\nBuilt in the QuantumSky_Lab software factory.\n" % a.name)
    put("CLAUDE.md", PROJECT_CLAUDE.format(imp=IMPORT_LINE, name=a.name))
    for rel, text in TEMPLATE_FILES.items():
        put(rel, text)
    put(".github/CODEOWNERS", "# LAB-07 07.4.5 - the Human Owner owns every path.\n* @%s\n" % owner)
    for d in TEMPLATE_DIRS:
        put(d + "/.gitkeep", "")
    print("bootstrap: %d files created in %s" % (len(created), proj))
    if a.commit:
        git(proj, "add", "-A")
        git(proj, "commit", "-q", "-m", "chore: bootstrap project template (factory-sync)\n\n"
            "Agent-Role: human\nEP-ID: EP-ONBOARD\nTask-ID: TASK-0000")
        print("committed on %s" % git(proj, "branch", "--show-current"))


# ------------------------------------------------------------------ adopt / upgrade

def install(proj, rel, previous_lock=None):
    # remove files that the previous FCP owned and the new one does not
    removed = []
    if previous_lock:
        for path in previous_lock.get("files", {}):
            if path not in rel.files and os.path.exists(os.path.join(proj, path)):
                os.remove(os.path.join(proj, path))
                removed.append(path)
    for path, data in rel.files.items():
        mode = 0o755 if path.startswith(".claude/hooks/") and path.endswith(".py") else None
        write(os.path.join(proj, path), data, mode)
    project = read_json(os.path.join(proj, ".factory", "project-settings.json"), "project-settings.json")
    problems = check_project_settings(project)
    if problems:
        die("project-settings.json violates policy: " + "; ".join(problems))
    sdata = settings_bytes(render_settings(rel.baseline, project))
    write(os.path.join(proj, GENERATED_SETTINGS), sdata)
    policy = load_policy()
    write(os.path.join(proj, LOCK_PATH), lock_bytes(make_lock(rel, sdata, policy["source_repository"])))
    cm = os.path.join(proj, "CLAUDE.md")
    text = open(cm, encoding="utf-8").read() if os.path.exists(cm) else ""
    first = next((l.strip() for l in text.splitlines() if l.strip()), "")
    if first != IMPORT_LINE:
        write(cm, IMPORT_LINE + "\n\n" + text)
    return removed


def precheck_commit(proj, rel):
    """Refuse --commit before any file changes (CT-20 finding F-10): the working tree must be
    clean, and the branch factory/fcp-<version> (ADR-0003) must not exist locally or on origin."""
    if git(proj, "status", "--porcelain"):
        die("working tree is not clean; commit or remove the changes first (nothing was changed)")
    branch = "factory/fcp-%s" % rel.version
    for ref in ("refs/heads/" + branch, "refs/remotes/origin/" + branch):
        if git(proj, "rev-parse", "--verify", "--quiet", ref, check=False):
            die("branch %s already exists (%s); delete it after its pull request is merged or closed, "
                "then run again (nothing was changed)" % (branch, ref))


def commit_branch(proj, rel, verb):
    branch = "factory/fcp-%s" % rel.version
    git(proj, "switch", "-q", "-c", branch)
    git(proj, "add", "-A")
    git(proj, "commit", "-q", "-m", "chore(fcp): %s FCP %s\n\nSource: %s\n\nAgent-Role: human\n"
        "EP-ID: EP-FCP\nTask-ID: TASK-FCP" % (verb, rel.version, rel.commit))
    print("committed on branch %s" % branch)


def require_template(proj):
    for f in (".factory/project-settings.json", ".factory/applicability.yaml", ".factory/ci.yaml"):
        if not os.path.exists(os.path.join(proj, f)):
            die("%s missing - run `factory-sync bootstrap` first" % f)


def cmd_adopt(a):
    proj = os.path.realpath(a.project)
    if os.path.exists(os.path.join(proj, LOCK_PATH)):
        die("project already adopted an FCP - use upgrade")
    require_template(proj)
    rel = load_release(a.fcp, a.allow_unreleased)
    if a.commit:
        precheck_commit(proj, rel)
    install(proj, rel)
    print("adopted FCP %s (%s): %d factory-owned files" % (rel.version, rel.commit[:12], len(rel.files)))
    if a.commit:
        commit_branch(proj, rel, "adopt")


def cmd_upgrade(a):
    proj = os.path.realpath(a.project)
    lock = read_json(os.path.join(proj, LOCK_PATH), "factory.lock")
    rel = load_release(a.fcp, a.allow_unreleased)
    if rel.commit == lock.get("source_commit"):
        print("already on FCP %s (%s)" % (rel.version, rel.commit[:12]))
        return
    if a.commit:
        precheck_commit(proj, rel)
    removed = install(proj, rel, lock)
    print("upgraded FCP %s -> %s; removed %d obsolete files" % (lock.get("fcp_version"), rel.version, len(removed)))
    if a.commit:
        commit_branch(proj, rel, "upgrade to")


def cmd_render(a):
    proj = os.path.realpath(a.project)
    lock = read_json(os.path.join(proj, LOCK_PATH), "factory.lock")
    rel = FCPRelease(FACTORY_ROOT, lock["source_commit"])
    project = read_json(os.path.join(proj, ".factory", "project-settings.json"), "project-settings.json")
    problems = check_project_settings(project)
    if problems:
        die("project-settings.json violates policy: " + "; ".join(problems))
    sdata = settings_bytes(render_settings(rel.baseline, project))
    write(os.path.join(proj, GENERATED_SETTINGS), sdata)
    lock["generated"][GENERATED_SETTINGS] = __import__("hashlib").sha256(sdata).hexdigest()
    write(os.path.join(proj, LOCK_PATH), lock_bytes(lock))
    print("rendered %s and updated factory.lock" % GENERATED_SETTINGS)


def cmd_verify(a):
    proj = os.path.realpath(a.project)
    ctx = checks.Context(proj, resolve(proj, "HEAD"), resolve(proj, "HEAD"), factory=FACTORY_ROOT,
                         policy=load_policy())
    r = checks.run("factory/config-integrity", ctx)
    print(r.summary())
    if subprocess.run(["git", "-C", proj, "status", "--porcelain"], capture_output=True, text=True).stdout.strip():
        print("Note: uncommitted changes are not verified; commit them first.")
    sys.exit(0 if r.decision == "OPEN" else 1)


# ------------------------------------------------------------------ publish-evidence

def cmd_publish(a):
    proj = os.path.realpath(a.project)
    src = os.path.realpath(os.path.join(proj, a.source) if not os.path.isabs(a.source) else a.source)
    root = os.path.join(src, "evidence")
    if not os.path.isdir(root):
        die("no evidence/ directory in %s" % src)
    policy = load_policy()
    qa = policy["qa_identity"]
    packages = []
    for ep_id in sorted(os.listdir(root)):
        for sha in sorted(os.listdir(os.path.join(root, ep_id))):
            packages.append((ep_id, sha, os.path.join(root, ep_id, sha)))
    if not packages:
        die("no evidence packages found")
    branch_exists = subprocess.run(["git", "-C", proj, "rev-parse", "--verify", "--quiet", a.branch],
                                   capture_output=True).returncode == 0
    errors, files, total = [], [], 0
    for ep_id, sha, d in packages:
        if not SHA_RE.match(sha):
            errors.append("%s: directory name is not a full SHA" % sha)
            continue
        if subprocess.run(["git", "-C", proj, "cat-file", "-e", sha + "^{commit}"], capture_output=True).returncode:
            errors.append("%s: commit not in this repository" % sha[:12])
        target = ev.evidence_path(ep_id, sha)
        errs = []
        manifest = {}
        present = set(os.listdir(d))
        if not present & {"qa-verdict.json", "security-review.json", "model-validation.yaml"}:
            errs.append("package contains no qa-verdict.json, security-review.json or model-validation.yaml")
        try:
            if "qa-verdict.json" in present or "manifest.yaml" in present:
                with open(os.path.join(d, "manifest.yaml"), encoding="utf-8") as fh:
                    manifest = load_yaml(fh.read(), "manifest.yaml") or {}
                ev.validate_manifest(manifest, ep_id, sha, errs, require_publication=False)
                with open(os.path.join(d, "qa-verdict.json"), encoding="utf-8") as fh:
                    verdict = load_json_text(fh.read(), "qa-verdict.json")
                ev.validate_verdict(verdict, ep_id, verdict.get("task_id"), sha, "independent-qa", errs)
            if "security-review.json" in present:
                with open(os.path.join(d, "security-review.json"), encoding="utf-8") as fh:
                    review = load_json_text(fh.read(), "security-review.json")
                ev.validate_verdict(review, ep_id, None, sha, "security-reviewer", errs, what="security-review.json")
            if "model-validation.yaml" in present:
                with open(os.path.join(d, "model-validation.yaml"), encoding="utf-8") as fh:
                    model = load_yaml(fh.read(), "model-validation.yaml") or {}
                if model.get("commit_sha") != sha:
                    errs.append("model-validation.yaml names %s, not %s" % (model.get("commit_sha"), sha))
        except (OSError, InputError) as exc:
            errs.append(str(exc))
        for ref in ev.referenced_artifacts(manifest):
            if not os.path.isfile(os.path.join(d, ref)):
                errs.append("referenced artifact missing: %s" % ref)
        errors += ["%s/%s: %s" % (ep_id, sha[:12], e) for e in errs]
        for dirpath, _, names in os.walk(d):
            for n in names:
                p = os.path.join(dirpath, n)
                size = os.path.getsize(p)
                total += size
                rel = os.path.relpath(p, d).replace(os.sep, "/")
                if size > MAX_FILE:
                    errors.append("%s exceeds %d bytes" % (rel, MAX_FILE))
                with open(p, "rb") as fh:
                    hits = ev.scan_sensitive(fh.read().decode("utf-8", errors="ignore"))
                if hits:
                    errors.append("sensitive data in %s/%s: %s" % (target, rel, ", ".join(hits)))
                if branch_exists and subprocess.run(
                        ["git", "-C", proj, "cat-file", "-e", "%s:%s/%s" % (a.branch, target, rel)],
                        capture_output=True).returncode == 0:
                    errors.append("%s/%s already published (append-only)" % (target, rel))
                files.append((target + "/" + rel, p, rel == "manifest.yaml"))
    if total > MAX_TOTAL:
        errors.append("evidence exceeds %d bytes in total" % MAX_TOTAL)
    if errors:
        die("publication refused:\n  - " + "\n  - ".join(errors))

    # One append-only commit on the evidence branch, built with a temporary index (working tree untouched).
    tmp = tempfile.mkdtemp(prefix="qts-pub-")
    env = {"GIT_INDEX_FILE": os.path.join(tmp, "index"), "GIT_AUTHOR_NAME": qa["name"],
           "GIT_AUTHOR_EMAIL": a.qa_email or "qa@labfactory.invalid", "GIT_COMMITTER_NAME": qa["name"],
           "GIT_COMMITTER_EMAIL": a.qa_email or "qa@labfactory.invalid"}
    try:
        if branch_exists:
            git(proj, "read-tree", a.branch, env=env)
        for target, path, is_manifest in files:
            if is_manifest:
                with open(path, encoding="utf-8") as fh:
                    text = fh.read().rstrip("\n")
                text += "\npublication:\n  run_id: %s\n  publisher: %s\n" % (json.dumps(a.run_id), json.dumps(qa["name"]))
                staged = os.path.join(tmp, "manifest.yaml")
                write(staged, text)
                path = staged
            blob = git(proj, "hash-object", "-w", path, env=env)
            git(proj, "update-index", "--add", "--cacheinfo", "100644,%s,%s" % (blob, target), env=env)
        tree = git(proj, "write-tree", env=env)
        msg = "evidence: publish %s\n\nRun: %s\nAgent-Role: independent-qa" % (
            ", ".join("%s/%s" % (e, s[:12]) for e, s, _ in packages), a.run_id)
        args = ["commit-tree", tree, "-m", msg] + (["-p", a.branch] if branch_exists else [])
        commit = git(proj, *args, env=env)
        git(proj, "update-ref", "refs/heads/" + a.branch, commit)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("published %d package(s) to %s as %s (commit %s)" % (len(packages), a.branch, qa["name"], commit[:12]))
    print("Note: locally the QA identity is commit metadata only; authenticated publication by the ID-QA "
          "GitHub App is roadmap step 6.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bootstrap"); b.add_argument("project"); b.add_argument("--name", required=True)
    b.add_argument("--owner"); b.add_argument("--commit", action="store_true")
    for name in ("adopt", "upgrade"):
        p = sub.add_parser(name); p.add_argument("project"); p.add_argument("--fcp", default="HEAD")
        p.add_argument("--commit", action="store_true"); p.add_argument("--allow-unreleased", action="store_true")
    v = sub.add_parser("verify"); v.add_argument("project")
    r = sub.add_parser("render-settings"); r.add_argument("project")
    pe = sub.add_parser("publish-evidence"); pe.add_argument("project"); pe.add_argument("--run-id", required=True)
    pe.add_argument("--from", dest="source", default=".evidence-out"); pe.add_argument("--branch", default="factory/evidence")
    pe.add_argument("--qa-email")
    a = ap.parse_args()
    {"bootstrap": cmd_bootstrap, "adopt": cmd_adopt, "upgrade": cmd_upgrade, "verify": cmd_verify,
     "render-settings": cmd_render, "publish-evidence": cmd_publish}[a.cmd](a)


if __name__ == "__main__":
    main()
