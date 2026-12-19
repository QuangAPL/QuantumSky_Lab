"""Factory Configuration Package access, settings rendering, and settings policy.

The FCP is always read from a commit of the factory repository (never from a
project working tree), so the expected files and hashes are trustworthy
(LAB-07 07.2.6 rule 2; LAB-09 09.6).
"""
import copy
import hashlib
import io
import json
import re
import tarfile

from .common import InputError, git_bytes, resolve, show

FCP_DIR = "factory-config"
IMPORT_LINE = "@.claude/CLAUDE.factory.md"

# FCP source path prefix -> project install prefix. Files outside the map are not installed.
INSTALL_MAP = (
    ("factory-config/CLAUDE.factory.md", ".claude/CLAUDE.factory.md"),
    ("factory-config/.claude/rules/", ".claude/rules/"),
    ("factory-config/.claude/agents/", ".claude/agents/"),
    ("factory-config/.claude/skills/", ".claude/skills/"),
    ("factory-config/.claude/hooks/", ".claude/hooks/"),
    ("factory-config/.claude/profiles/", ".claude/profiles/"),
    ("factory-config/github/PULL_REQUEST_TEMPLATE.md", ".github/PULL_REQUEST_TEMPLATE.md"),
    ("factory-config/github/ISSUE_TEMPLATE/", ".github/ISSUE_TEMPLATE/"),
    ("factory-config/github/labels.yml", ".github/labels.yml"),
    ("factory-config/github/workflows/", ".github/workflows/"),
)
SETTINGS_BASELINE = "factory-config/.claude/settings.json"
CODEOWNERS_TEMPLATE = "factory-config/github/CODEOWNERS"
GENERATED_SETTINGS = ".claude/settings.json"
LOCK_PATH = ".claude/factory.lock"
EXCLUDE = re.compile(r"(^|/)__pycache__/|\.pyc$|(^|/)\.DS_Store$")


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def install_path(src):
    for s, d in INSTALL_MAP:
        if s.endswith("/") and src.startswith(s):
            return d + src[len(s):]
        if src == s:
            return d
    return None


class FCPRelease:
    """The FCP as contained in one factory commit."""

    def __init__(self, factory_repo, ref="HEAD"):
        self.repo = factory_repo
        self.commit = resolve(factory_repo, ref)
        meta = show(factory_repo, self.commit, FCP_DIR + "/fcp.json")
        try:
            self.meta = json.loads(meta)
        except ValueError:
            raise InputError("fcp.json at %s is not valid JSON" % self.commit[:12])
        self.version = self.meta.get("version")
        if not self.version:
            raise InputError("fcp.json has no version")
        self.files = {}   # install path -> bytes
        archive = git_bytes(factory_repo, "archive", "--format=tar", self.commit, FCP_DIR)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            for member in tar.getmembers():
                if not member.isfile() or EXCLUDE.search(member.name):
                    continue
                dest = install_path(member.name)
                if dest:
                    self.files[dest] = tar.extractfile(member).read()
        try:
            self.baseline = json.loads(show(factory_repo, self.commit, SETTINGS_BASELINE))
        except ValueError:
            raise InputError("FCP settings baseline is not valid JSON")
        self.codeowners_template = show(factory_repo, self.commit, CODEOWNERS_TEMPLATE, required=False) or ""

    @property
    def released(self):
        status = str(self.meta.get("status", ""))
        if not status.startswith("released"):
            return False
        changelog = show(self.repo, self.commit, "CHANGELOG.md", required=False) or ""
        return ("## [FCP %s]" % self.version) in changelog

    def hashes(self):
        return {p: sha256_bytes(b) for p, b in sorted(self.files.items())}

    def is_owned(self, path):
        return path in self.files


# ------------------------------------------------------------------ settings

PERMITTED_TOP = {"permissions", "env"}
PERMITTED_PERMS = {"allow", "deny", "ask"}
FORBIDDEN_ALLOW = [
    re.compile(r"^Bash\(\*\)$"), re.compile(r"^Bash$"), re.compile(r"^(Edit|Write|Read|NotebookEdit)(\(\*\*?\))?$"),
    re.compile(r"git\s+push", re.I), re.compile(r"^Bash\(gh\b", re.I), re.compile(r"git\s+config", re.I),
    re.compile(r"\.env|secrets|\.ssh|\.aws|\.config/gh", re.I),
    re.compile(r"^(Edit|Write|NotebookEdit)\((/?CLAUDE\.md|/?\.claude|/?\.github|/?\.factory|/?docs/governance)", re.I),
    re.compile(r"^Bash\(\s*\*"),            # Bash(*...), Bash(* *)
    re.compile(r"^Bash\(\s*(sudo|sh|bash|zsh|dash|env|xargs|eval|exec|python[0-9.]*|node|perl|ruby|curl|wget)"
               r"(\s+\*|\s*:\*|\s*\*)\s*\)$", re.I),   # interpreter or shell with an arbitrary argument
    re.compile(r"WebFetch|WebSearch|mcp__", re.I),
]
SECRETISH_ENV = re.compile(r"(SECRET|TOKEN|PASSWORD|PASSWD|API_?KEY|PRIVATE)", re.I)


def check_project_settings(data):
    """Return a list of policy violations for .factory/project-settings.json (LAB-09 09.6.7)."""
    errs = []
    if not isinstance(data, dict):
        return ["project-settings.json must be a JSON object"]
    for key in data:
        if key not in PERMITTED_TOP and key != "$schema":
            errs.append("key '%s' is not permitted in project-settings.json" % key)
    perms = data.get("permissions", {})
    if not isinstance(perms, dict):
        errs.append("'permissions' must be an object")
        perms = {}
    for key, rules in perms.items():
        if key not in PERMITTED_PERMS:
            errs.append("permissions.%s is not permitted (only allow, deny, ask)" % key)
            continue
        if not isinstance(rules, list) or not all(isinstance(r, str) for r in rules):
            errs.append("permissions.%s must be a list of strings" % key)
            continue
        if key == "allow":
            for r in rules:
                if any(p.search(r) for p in FORBIDDEN_ALLOW):
                    errs.append("allow rule '%s' is not permitted (governed path, push, gh, secrets, network, "
                                "or broad wildcard)" % r)
    env = data.get("env", {})
    if not isinstance(env, dict):
        errs.append("'env' must be an object")
    else:
        for k, v in env.items():
            if SECRETISH_ENV.search(k) or not isinstance(v, str):
                errs.append("env '%s' is not permitted (secret-like name or non-string value)" % k)
    return errs


def render_settings(baseline, project):
    """FCP baseline + project additions. Lists are extended, never reduced."""
    out = copy.deepcopy(baseline)
    perms = out.setdefault("permissions", {})
    for key in ("allow", "deny", "ask"):
        for rule in (project or {}).get("permissions", {}).get(key, []):
            lst = perms.setdefault(key, [])
            if rule not in lst:
                lst.append(rule)
    if (project or {}).get("env"):
        env = out.setdefault("env", {})
        env.update(project["env"])
    return out


def settings_bytes(settings):
    return (json.dumps(settings, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def make_lock(release, settings_data, source_repository):
    return {
        "fcp_version": release.version,
        "source_repository": source_repository,
        "source_commit": release.commit,
        "files": release.hashes(),
        "generated": {GENERATED_SETTINGS: sha256_bytes(settings_data)},
    }


def lock_bytes(lock):
    return (json.dumps(lock, indent=2) + "\n").encode("utf-8")
