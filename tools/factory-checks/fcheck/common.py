"""Shared helpers for the QuantumSky_Lab gatekeeper (LAB-07 07.6).

Standard library plus PyYAML. Everything is deterministic and offline.
A helper that cannot obtain its input raises InputError; the gatekeeper turns
that into BLOCKED (fail closed, LAB-07 07.6.11).
"""
import fnmatch
import json
import os
import re
import subprocess

ROLES = (
    "orchestrator", "spec-analyst", "solution-architect", "developer", "test-engineer",
    "independent-qa", "security-reviewer", "release-manager", "documentation-engineer",
)
OUTCOMES = ("PASS", "PASS_WITH_OBSERVATIONS", "FAIL", "INCONCLUSIVE", "NOT_APPLICABLE")
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
POLICY_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "policy.json")


class InputError(Exception):
    """An input needed for the decision is missing, unreadable, or malformed."""


# ------------------------------------------------------------------ results

def decision_for(outcome):
    """LAB-05 05.2 7.1: recorded result -> binary gate decision."""
    return "OPEN" if outcome in ("PASS", "PASS_WITH_OBSERVATIONS", "NOT_APPLICABLE") else "BLOCKED"


def normalize_outcome(value):
    if not isinstance(value, str):
        return None
    v = value.strip().upper().replace(" ", "_")
    return v if v in OUTCOMES else None


class Result:
    def __init__(self, check, head_sha, criteria):
        self.check = check
        self.head_sha = head_sha
        self.criteria = list(criteria)
        self.errors = []          # each makes the outcome FAIL
        self.missing = []         # each makes the outcome INCONCLUSIVE (input missing / unverifiable)
        self.observations = []
        self.notes = []
        self.not_applicable = None

    def error(self, msg):
        self.errors.append(msg)

    def miss(self, msg):
        self.missing.append(msg)

    def observe(self, msg):
        self.observations.append(msg)

    def note(self, msg):
        self.notes.append(msg)

    @property
    def outcome(self):
        if self.errors:
            return "FAIL"
        if self.missing:
            return "INCONCLUSIVE"
        if self.not_applicable:
            return "NOT_APPLICABLE"
        return "PASS_WITH_OBSERVATIONS" if self.observations else "PASS"

    @property
    def decision(self):
        return decision_for(self.outcome)

    def to_dict(self):
        return {
            "check": self.check, "head_sha": self.head_sha, "outcome": self.outcome,
            "decision": self.decision, "conclusion": "success" if self.decision == "OPEN" else "failure",
            "criteria": self.criteria, "errors": self.errors, "missing": self.missing,
            "observations": self.observations, "not_applicable": self.not_applicable, "notes": self.notes,
        }

    def summary(self):
        lines = ["## %s — %s" % (self.check, self.decision), "",
                 "| Field | Value |", "|---|---|",
                 "| Head SHA | `%s` |" % (self.head_sha or "unknown"),
                 "| Outcome | %s |" % self.outcome,
                 "| Gate criteria | %s |" % ", ".join(self.criteria), ""]
        if self.not_applicable:
            lines += ["**NOT APPLICABLE:** " + self.not_applicable, ""]
        for title, items in (("Failed (INVALID)", self.errors), ("Missing or unverifiable (MISSING)", self.missing),
                             ("Observations", self.observations), ("Notes", self.notes)):
            if items:
                lines.append("**%s**" % title)
                lines += ["- " + i for i in items]
                lines.append("")
        return "\n".join(lines)


# ------------------------------------------------------------------ git

def git(repo, *args, check=True):
    p = subprocess.run(["git", "-C", repo] + list(args), capture_output=True, text=True)
    if check and p.returncode != 0:
        raise InputError("git %s failed: %s" % (" ".join(args[:3]), p.stderr.strip()[:200]))
    return p.stdout


def git_bytes(repo, *args):
    p = subprocess.run(["git", "-C", repo] + list(args), capture_output=True)
    if p.returncode != 0:
        raise InputError("git %s failed" % " ".join(args[:3]))
    return p.stdout


def resolve(repo, ref):
    out = git(repo, "rev-parse", "--verify", "--quiet", ref + "^{commit}", check=False).strip()
    if not SHA_RE.match(out):
        raise InputError("cannot resolve '%s' to a commit" % ref)
    return out


def show(repo, ref, path, required=True):
    p = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (ref, path)], capture_output=True)
    if p.returncode != 0:
        if required:
            raise InputError("'%s' not found at %s" % (path, ref[:12]))
        return None
    return p.stdout.decode("utf-8", errors="replace")


def exists_at(repo, ref, path):
    return subprocess.run(["git", "-C", repo, "cat-file", "-e", "%s:%s" % (ref, path)],
                          capture_output=True).returncode == 0


def is_ancestor(repo, a, b):
    return subprocess.run(["git", "-C", repo, "merge-base", "--is-ancestor", a, b],
                          capture_output=True).returncode == 0


def merge_base(repo, base, head):
    out = git(repo, "merge-base", base, head).strip()
    if not SHA_RE.match(out):
        raise InputError("no merge base between base and head")
    return out


def nul_paths(out):
    """Paths from git output produced with -z: verbatim, never quoted or escaped (SEC-FCP-0.2.1 X-01:
    without -z git quotes names with non-ASCII characters, '"' or '\\', and path rules miss them)."""
    return [p for p in out.split("\x00") if p]


def changed_paths(repo, base, head):
    mb = merge_base(repo, base, head)
    return nul_paths(git(repo, "diff", "--name-only", "--no-renames", "-z", mb, head))


def tree_entries(repo, ref):
    """(mode, path) for every entry of the tree, verbatim (-z)."""
    out = []
    for rec in nul_paths(git(repo, "ls-tree", "-r", "-z", ref)):
        meta, _, path = rec.partition("\t")
        out.append((meta.split()[0], path))
    return out


def tree_paths(repo, ref, *paths):
    return nul_paths(git(repo, "ls-tree", "-r", "--name-only", "-z", ref, *paths))


def numstat(repo, base, head):
    mb = merge_base(repo, base, head)
    rows = []
    for rec in nul_paths(git(repo, "diff", "--numstat", "--no-renames", "-z", mb, head)):
        a, d, path = rec.split("\t", 2)
        rows.append((0 if a == "-" else int(a), 0 if d == "-" else int(d), path))
    return rows


def pr_commits(repo, base, head):
    """Commits in base..head as (sha, parent_count, message)."""
    out = git(repo, "log", "--format=%H%x00%P%x00%B%x1e", "%s..%s" % (base, head))
    commits = []
    for rec in out.split("\x1e"):
        rec = rec.strip("\n")
        if not rec:
            continue
        sha, parents, body = rec.split("\x00", 2)
        commits.append((sha, len(parents.split()), body))
    return commits


def trailers(message):
    found = {}
    for line in message.splitlines():
        m = re.match(r"^([A-Za-z][A-Za-z-]*):\s*(.+?)\s*$", line)
        if m:
            found.setdefault(m.group(1), m.group(2))
    return found


# ------------------------------------------------------------------ data formats

def load_yaml(text, what):
    try:
        import yaml
    except ImportError:
        raise InputError("PyYAML is not installed (pip install -r tools/requirements.txt)")
    try:
        return yaml.safe_load(text)
    except Exception as exc:
        raise InputError("%s is not valid YAML: %s" % (what, str(exc).splitlines()[0]))


def load_json_text(text, what):
    try:
        return json.loads(text)
    except Exception as exc:
        raise InputError("%s is not valid JSON: %s" % (what, exc))


def load_json_file(path, what):
    if not path or not os.path.isfile(path):
        raise InputError("%s not provided or not found (%s)" % (what, path))
    with open(path, encoding="utf-8") as fh:
        return load_json_text(fh.read(), what)


# Canonical front matter (SEC-FCP-0.2.1 V-01). A lifecycle document's status is read ONLY from
# front matter in this narrow form, so no YAML feature (quotes, escapes, anchors, tags, block
# scalars, comments, merge keys, flow style) can produce a status. The same definition is in
# factory-config/.claude/hooks/factory_common.py (HK-03) and tools/factory-checks/fcheck/common.py
# (gatekeeper); keep them identical.
CANON_KEY = re.compile(r"^([a-z][a-z0-9_]*):(?: (.*))?$")
CANON_EXTRA = set(" ._,()/+<>=-\u2013\u2014@&")  # besides letters and digits; – and — are common in titles


def _canon_value_ok(v):
    """A YAML plain scalar that every YAML reader takes literally: starts with a letter, digit or '(',
    then letters, digits (any script) and a few punctuation marks; no quotes, backslash, '#', ':',
    control or line-separator characters (SEC-FCP-0.2.1 V-01; CT-21L usability)."""
    if not v:
        return True
    if not (v[0].isalnum() or v[0] == "("):
        return False
    return all(c.isalnum() or c in CANON_EXTRA for c in v) and not v.endswith(" ")


def canonical_problem(text):
    """None if the front matter is canonical with a lower-case word as status, else the reason."""
    if not isinstance(text, str) or not text.startswith("---\n"):
        return "the text must start with a line '---'"
    keys = {}
    for n, line in enumerate(text.split("\n")[1:42], start=2):
        if line == "---":
            status = keys.get("status")
            if status is None:
                return "the front matter has no 'status:' line"
            if not re.match(r"^[a-z]+$", status):
                return "line 'status: %s' must be one lower-case word, e.g. 'status: draft'" % status
            return None
        m = CANON_KEY.match(line)
        if not m:
            return "line %d %r is not 'key: value' (lower-case key, one space after ':')" % (n, line[:60])
        if m.group(1) in keys:
            return "line %d repeats the key %r" % (n, m.group(1))
        if not _canon_value_ok(m.group(2) or ""):
            return ("line %d %r: values are plain text: start with a letter or digit; no quotes, ':', '#', "
                    "or backslash" % (n, line[:60]))
        keys[m.group(1)] = m.group(2) or ""
    return "no closing '---' line within 40 lines"


def canonical_status(text):
    """The lower-case status of a document whose front matter is canonical, else None.
    Canonical: the text starts with '---\\n'; then up to 40 lines 'key: value' (lower-case key,
    plain value, unique keys) until a line '---'; one 'status' key whose value is a lower-case
    word; no carriage returns or BOM."""
    if canonical_problem(text) is not None:
        return None
    for line in text.split("\n")[1:42]:
        if line == "---":
            break
        if line.startswith("status: "):
            return line[len("status: "):]
    return None


def front_matter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*(\n|$)", text or "", re.S)
    if not m:
        return {}
    data = load_yaml(m.group(1), "front matter")
    return data if isinstance(data, dict) else {}


def load_policy(path=None):
    with open(path or POLICY_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def identity_matches(identity, name, email):
    """identity: {"name": ..., "email_suffix": ...} from policy.json."""
    if not identity:
        return False
    if name != identity.get("name"):
        return False
    suffix = identity.get("email_suffix")
    return not suffix or (email or "").endswith(suffix)


# ------------------------------------------------------------------ globs

def glob_match(path, pattern):
    if pattern.endswith("/**"):
        base = pattern[:-3]
        return path == base or path.startswith(base + "/")
    if "**" in pattern:
        regex = re.escape(pattern).replace(r"\*\*/", "(.*/)?").replace(r"\*\*", ".*").replace(r"\*", "[^/]*")
        return re.fullmatch(regex, path) is not None
    return fnmatch.fnmatchcase(path, pattern)


def match_any(path, patterns):
    return any(glob_match(path, p) for p in patterns or [])
