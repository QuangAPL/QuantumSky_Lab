"""The seven required status checks (LAB-06 H-05, LAB-07 07.6.3).

Each function takes a Context and returns a Result. Inputs are read from the
base branch (rules, thresholds, applicability), the head SHA (deliverables),
the evidence branch, the trusted factory repository, and result files produced
by untrusted jobs (treated as data). Anything that cannot be determined is
reported as MISSING, which makes the decision BLOCKED.
"""
import json
import os
import re

from . import evidence as ev
from .common import (ROLES, InputError, Result, canonical_status, changed_paths, glob_match, exists_at, front_matter, git,
                     identity_matches, is_ancestor, load_json_file, load_json_text, load_yaml, match_any,
                     merge_base, numstat, pr_commits, show, trailers, tree_entries, tree_paths)
from .fcp import (GENERATED_SETTINGS, IMPORT_LINE, LOCK_PATH, FCPRelease, check_project_settings,
                  render_settings, sha256_bytes)

BRANCH_RE = re.compile(r"^ep-([0-9]{4})/task-([0-9]{4})-[a-z0-9-]+$")
TITLE_RE = re.compile(r"^\[(EP-[A-Z0-9]+(?:-[A-Z0-9]+)*-([0-9]{4}))\]\[(TASK-([0-9]{4}))\]\s+\S")
SPEC_LINK_RE = re.compile(r"(docs/specs/[A-Za-z0-9._/-]+\.md)")
CONTROL_DIRS = (".claude", ".github")
CONTROL_NAMES = ("claude.md", "claude.local.md", "agents.md", ".mcp.json", "codeowners")
CONTROL_ALLOWED = ("CLAUDE.md", ".github/CODEOWNERS")
LIFECYCLE_AREAS = ("docs/specs/**", "docs/architecture/**", "docs/adr/**", "docs/charter/**")
SIZE_THRESHOLD = 400
EXECUTABLE_STATES = ("READY", "IN_PROGRESS")
SYNC_BRANCH_RE = re.compile(r"^factory/fcp-[0-9]+\.[0-9]+\.[0-9]+$")
SECTIONS = ("SIZE", "CLEANUP", "HAPPY PATH", "EDGE CASES")


class Context:
    def __init__(self, repo, base, head, pr=None, factory=None, evidence_ref="factory/evidence",
                 ci_results=None, security_results=None, policy=None, job_results=None):
        self.repo, self.base, self.head = repo, base, head
        self.pr = pr or {}
        self.factory, self.evidence_ref = factory, evidence_ref
        self.ci_results, self.security_results = ci_results, security_results
        self.policy = policy or {}
        # Conclusions of the untrusted jobs as recorded by the CI platform (e.g. needs.ci-run.result).
        # PR code can rewrite a results file, but not the job conclusion the runner records.
        self.job_results = job_results or {}

    def ids(self):
        """EP-ID and TASK-ID from the PR context, else from the title."""
        ep = (self.pr.get("ep") or {}).get("id")
        task = (self.pr.get("task") or {}).get("id")
        m = TITLE_RE.match(self.pr.get("title") or "")
        if m:
            ep, task = ep or m.group(1), task or m.group(3)
        if not ep or not task:
            raise InputError("EP-ID and TASK-ID cannot be determined from the pull request")
        return ep, task

    def applicability(self):
        text = show(self.repo, self.base, ".factory/applicability.yaml")
        data = load_yaml(text, ".factory/applicability.yaml (base)")
        if not isinstance(data, dict):
            raise InputError(".factory/applicability.yaml (base) is not a mapping")
        return data

    def labels(self):
        return set(self.pr.get("labels") or [])


def sync_pr(ctx):
    """True for an FCP distribution PR by ID-SYNC (ADR-0003).

    All must hold: PR author is the sync login, branch factory/fcp-<semver>, every commit
    authored by the sync identity, and only factory-owned configuration paths changed.
    """
    pr = ctx.pr or {}
    if pr.get("author") != ctx.policy.get("sync_login") or not SYNC_BRANCH_RE.match(pr.get("head_ref") or ""):
        return False
    for line in git(ctx.repo, "log", "--format=%an%x00%ae", "%s..%s" % (ctx.base, ctx.head)).splitlines():
        name, email = line.split("\x00")
        if not identity_matches(ctx.policy.get("sync_identity"), name, email):
            return False
    for p in changed_paths(ctx.repo, ctx.base, ctx.head):
        if p == ".github/CODEOWNERS" or not (p.startswith((".claude/", ".github/")) or p == "CLAUDE.md"):
            return False
    return True


SYNC_NA = "FCP distribution PR by ID-SYNC (ADR-0003): factory-owned configuration only; "

# ------------------------------------------------------------------ ADR-0004 lifecycle documents

EP_ID_PATTERN = r"EP-[A-Z0-9]+(?:-[A-Z0-9]+)*-([0-9]{4})"
DOC_KINDS = {
    # kind: (branch, title, agent roles allowed in Agent-Role, approval point)
    "charter": (re.compile(r"^charter/[a-z0-9-]+$"), re.compile(r"^charter: \S"),
                ("documentation-engineer",), "Project Charter baseline (LAB-09 09.4.5)"),
    "spec": (re.compile(r"^ep-([0-9]{4})/spec-[a-z0-9-]+$"), re.compile(r"^\[(%s)\] spec: \S" % EP_ID_PATTERN),
             ("spec-analyst",), "AP-1"),
    "arch": (re.compile(r"^ep-([0-9]{4})/arch-[a-z0-9-]+$"), re.compile(r"^\[(%s)\] arch: \S" % EP_ID_PATTERN),
             ("solution-architect",), "AP-2"),
}
DOC_NA = "lifecycle document PR (ADR-0004): "


def _doc_ep_id(ctx):
    ep = (ctx.pr.get("ep") or {}).get("id")
    if ep:
        return ep
    for kind in ("spec", "arch"):
        m = DOC_KINDS[kind][1].match(ctx.pr.get("title") or "")
        if m:
            return m.group(1)
    return None


def doc_areas(kind, ep_id):
    if kind == "charter":
        return ["docs/charter/**"]
    if kind == "spec":
        return ["docs/specs/%s/**" % ep_id] if ep_id else []
    return ["docs/architecture/**", "docs/adr/**"]


def doc_pr(ctx):
    """Kind of a lifecycle document PR (ADR-0004 §1), or None.

    The branch must match a document class and every changed path must lie in that class's
    document area; one path outside it makes the PR an ordinary task PR.
    """
    pr = ctx.pr or {}
    branch = pr.get("head_ref") or ""
    kind = next((k for k, v in DOC_KINDS.items() if v[0].match(branch)), None)
    if kind is None:
        return None
    areas = doc_areas(kind, _doc_ep_id(ctx))
    paths = changed_paths(ctx.repo, ctx.base, ctx.head)
    if not areas or not paths or not all(match_any(p, areas) for p in paths):
        return None
    return kind


def _owner_review(ctx):
    """State and commit of the Human Owner's latest decisive review, from the PR context."""
    reviews = ctx.pr.get("reviews")
    if reviews is None:
        return None, None
    owner = ctx.policy.get("human_owner")
    last = None
    for rv in reviews:
        if rv.get("user") == owner and rv.get("state") in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            last = rv
    return (last.get("state"), last.get("commit_id")) if last else (None, None)


def doc_hygiene(ctx, kind, r):
    """factory/pr-hygiene for lifecycle document PRs (ADR-0004 §1-§2)."""
    branch_re, title_re, roles, ap = DOC_KINDS[kind]
    pr = ctx.pr
    owner = ctx.policy.get("human_owner")
    dev = (ctx.policy.get("dev_identity") or {}).get("name")
    r.note("lifecycle document PR (ADR-0004): %s" % kind)
    if pr.get("head_sha") and pr["head_sha"] != ctx.head:
        r.error("pull request head %s differs from evaluated SHA" % pr["head_sha"])
    if pr.get("author") != dev:
        r.error("INVALID author %r: lifecycle document PRs are opened by %s; the Human Owner approves by review "
                "(ADR-0004 §1)" % (pr.get("author"), dev))
    tm = title_re.match(pr.get("title") or "")
    if not tm:
        r.error("INVALID title %r (ADR-0004: %s)" % (pr.get("title"), title_re.pattern))

    ep_id = None
    if kind in ("spec", "arch"):
        ep_ctx = pr.get("ep") or {}
        ep_id = ep_ctx.get("id") or (tm.group(1) if tm else None)
        if not ep_ctx:
            r.miss("MISSING linked EP issue (EP: #n)")
        elif not ep_ctx.get("authorized_label_actor"):
            r.miss("MISSING 'ep-authorized' label on the EP issue (AP-0)")
        elif ep_ctx["authorized_label_actor"] != owner:
            r.error("INVALID EP authorization: 'ep-authorized' applied by %s, not by the Human Owner"
                    % ep_ctx["authorized_label_actor"])
        if tm and ep_ctx.get("id") and tm.group(1) != ep_ctx["id"]:
            r.error("INVALID title EP-ID %s differs from the linked EP %s" % (tm.group(1), ep_ctx["id"]))
        bm = branch_re.match(pr.get("head_ref") or "")
        if ep_id and bm and not ep_id.endswith("-" + bm.group(1)):
            r.error("INVALID branch number ep-%s does not match %s" % (bm.group(1), ep_id))
    if kind == "arch" and ep_id:
        specs = [p for p in tree_paths(ctx.repo, ctx.base, "docs/specs/%s" % ep_id) if p.endswith(".md")]
        approved = [p for p in specs
                    if canonical_status(show(ctx.repo, ctx.base, p, required=False) or "") == "approved"]
        if not approved:
            r.miss("MISSING approved specification for %s on the base branch (AP-1 precedes AP-2)" % ep_id)

    # Every changed document must be approved at the head (status set by the Human Owner).
    for path in changed_paths(ctx.repo, ctx.base, ctx.head):
        if os.path.basename(path).lower().startswith(".git"):
            r.error("INVALID %s: Git control files (.gitattributes, .gitignore, .gitmodules) are not "
                    "lifecycle documents (SEC-FCP-0.2.1 V-02)" % path)
            continue
        if not path.endswith(".md"):
            continue
        text = show(ctx.repo, ctx.head, path, required=False)
        if text is None:
            r.error("INVALID deletion of %s: lifecycle documents change only through a change request (SK-04)" % path)
            continue
        status = canonical_status(text)
        if status is None:
            r.error("INVALID front matter in %s: use the canonical form '---' / 'status: <word>' / 'key: value' "
                    "lines / '---' (SEC-FCP-0.2.1 V-01)" % path)
        elif status != "approved":
            r.miss("BLOCKED – awaiting %s: the Human Owner sets 'status: approved' in %s (now %r)"
                   % (ap, path, status))

    state, commit = _owner_review(ctx)
    if state is None and ctx.pr.get("reviews") is None:
        r.miss("MISSING review data in the pull request context")
    elif state != "APPROVED":
        r.miss("BLOCKED – awaiting the Human Owner's approving review (%s)" % ap)
    elif commit != ctx.head:
        r.miss("BLOCKED – the Human Owner's approval is for %s, not the head %s" % ((commit or "?")[:12], ctx.head[:12]))
    else:
        r.note("approved by %s at %s (%s)" % (owner, ctx.head[:12], ap))

    commits = pr_commits(ctx.repo, ctx.base, ctx.head)
    if not commits:
        r.error("INVALID pull request: no commits between base and head")
    for sha, parents, msg in commits:
        if parents > 1:
            continue
        t = trailers(msg)
        role = t.get("Agent-Role")
        if not role:
            r.note("commit %s has no Agent-Role trailer: treated as a Human Owner edit, covered by the "
                   "approving review" % sha[:12])
            continue
        if role not in roles and role != "human":
            r.error("INVALID commit %s: Agent-Role %r may not author a %s document" % (sha[:12], role, kind))
        if ep_id and t.get("EP-ID") != ep_id:
            r.error("INVALID commit %s: EP-ID %r, expected %s" % (sha[:12], t.get("EP-ID"), ep_id))
    return r


def _md_sections(text):
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            cur = m.group(1).strip()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: re.sub(r"<!--.*?-->", "", "\n".join(v), flags=re.S).strip() for k, v in out.items()}


# ================================================================== factory/pr-hygiene

def pr_hygiene(ctx):
    r = Result("factory/pr-hygiene", ctx.head, ["QG03-C01", "QG03-C02", "QG03-C03", "QG03-C07", "E-01"])
    pr = ctx.pr
    if not pr:
        r.miss("pull request metadata not provided")
        return r
    if sync_pr(ctx):
        r.not_applicable = SYNC_NA + "traceability through factory.lock and the FCP release record"
        return r
    kind = doc_pr(ctx)
    if kind:
        return doc_hygiene(ctx, kind, r)
    if pr.get("head_sha") and pr["head_sha"] != ctx.head:
        r.error("pull request head %s differs from evaluated SHA" % pr["head_sha"])

    branch = pr.get("head_ref") or ""
    bm = BRANCH_RE.match(branch)
    if not branch:
        r.miss("MISSING branch name")
    elif not bm:
        r.error("INVALID branch '%s' (A-01: ep-NNNN/task-NNNN-slug)" % branch)

    tm = TITLE_RE.match(pr.get("title") or "")
    if not pr.get("title"):
        r.miss("MISSING pull request title")
    elif not tm:
        r.error("INVALID title %r (A-03: [<EP-ID>][<TASK-ID>] <summary>)" % pr.get("title"))
    ep_ctx, task_ctx = pr.get("ep") or {}, pr.get("task") or {}
    ep_id = ep_ctx.get("id") or (tm.group(1) if tm else None)
    task_id = task_ctx.get("id") or (tm.group(3) if tm else None)
    if tm:
        if ep_ctx.get("id") and ep_ctx["id"] != tm.group(1):
            r.error("INVALID title EP-ID %s differs from the linked EP %s" % (tm.group(1), ep_ctx["id"]))
        if task_ctx.get("id") and task_ctx["id"] != tm.group(3):
            r.error("INVALID title TASK-ID %s differs from the linked task %s" % (tm.group(3), task_ctx["id"]))
        if bm and (bm.group(1) != tm.group(2) or bm.group(2) != tm.group(4)):
            r.error("INVALID branch numbers ep-%s/task-%s do not match %s / %s"
                    % (bm.group(1), bm.group(2), tm.group(1), tm.group(3)))

    # EP authorization (AP-0) and task state (LAB-07 07.5.2)
    owner = ctx.policy.get("human_owner")
    if not ep_ctx:
        r.miss("MISSING linked EP issue")
    elif not ep_ctx.get("authorized_label_actor"):
        r.miss("MISSING 'ep-authorized' label on the EP issue (AP-0)")
    elif ep_ctx["authorized_label_actor"] != owner:
        r.error("INVALID EP authorization: 'ep-authorized' applied by %s, not by the Human Owner"
                % ep_ctx["authorized_label_actor"])
    if not task_ctx:
        r.miss("MISSING linked TASK issue")
    else:
        if task_ctx.get("ep_id") and ep_id and task_ctx["ep_id"] != ep_id:
            r.error("INVALID task %s belongs to %s, not %s" % (task_id, task_ctx["ep_id"], ep_id))
        if task_ctx.get("state") not in EXECUTABLE_STATES:
            r.error("INVALID task state %r (must be READY or IN_PROGRESS)" % task_ctx.get("state"))

    # Body: specification, scope, Self-Test Report link, size justification
    body = pr.get("body") or ""
    sections = _md_sections(body)
    specs = sorted(set(SPEC_LINK_RE.findall(body)))
    if not specs:
        r.miss("MISSING link to the approved specification (docs/specs/...md)")
    # Lifecycle documents change only through a document PR approved by the Human Owner (ADR-0004);
    # a task PR may not touch them (SEC-FCP-0.2.1 W-01).
    for path in changed_paths(ctx.repo, ctx.base, ctx.head):
        if any(glob_match(path.casefold(), a) for a in LIFECYCLE_AREAS) or \
                os.path.basename(path).casefold() in (".gitattributes", ".gitmodules"):
            r.error("INVALID %s: a task pull request may not change lifecycle documents or Git control files; "
                    "use a document pull request (ADR-0004) or a change request (SK-04)" % path)
    for spec in specs:
        if ep_id and not spec.startswith("docs/specs/%s/" % ep_id):
            r.error("INVALID specification link %s: the specification of %s is under docs/specs/%s/ "
                    "(SEC-FCP-0.2.1 W-05)" % (spec, ep_id, ep_id))
        text = show(ctx.repo, ctx.base, spec, required=False)
        if text is None:
            r.error("INVALID specification link %s: not on the base branch" % spec)
            continue
        status = canonical_status(text)
        if status != "approved":
            r.error("INVALID specification %s: status %r on the base branch, not 'approved' in canonical front "
                    "matter (AP-1)" % (spec, status))
    if not sections.get("Scope"):
        r.miss("MISSING scope statement (## Scope)")
    if ep_id and task_id and ("docs/selftest/%s/%s.md" % (ep_id, task_id)) not in body:
        r.miss("MISSING link to docs/selftest/%s/%s.md" % (ep_id, task_id))

    exclusions = [l.strip() for l in (show(ctx.repo, ctx.base, ".factory/size-exclusions", required=False) or "")
                  .splitlines() if l.strip() and not l.startswith("#")]
    rows = numstat(ctx.repo, ctx.base, ctx.head)
    counted = sum(a + d for a, d, p in rows if not match_any(p, exclusions) and not match_any(os.path.basename(p), exclusions))
    r.note("changed lines (excluding size-exclusions): %d" % counted)
    if counted > SIZE_THRESHOLD:
        just = sections.get("Size Justification") or sections.get("Size") or ""
        if just:
            r.observe("%d changed lines exceed %d; justification provided for the Human Owner (AP-6)"
                      % (counted, SIZE_THRESHOLD))
        else:
            r.error("INVALID size: %d changed lines exceed %d without a size justification" % (counted, SIZE_THRESHOLD))

    # Commit trailers (A-02)
    commits = pr_commits(ctx.repo, ctx.base, ctx.head)
    if not commits:
        r.error("INVALID pull request: no commits between base and head")
    for sha, parents, msg in commits:
        if parents > 1:
            continue
        t = trailers(msg)
        role = t.get("Agent-Role")
        if not role:
            r.error("INVALID commit %s: missing Agent-Role trailer" % sha[:12])
            continue
        if role not in ROLES and role != "human":
            r.error("INVALID commit %s: Agent-Role %r is not a factory role" % (sha[:12], role))
        if t.get("EP-ID") != ep_id:
            r.error("INVALID commit %s: EP-ID %r, expected %s" % (sha[:12], t.get("EP-ID"), ep_id))
        if t.get("Task-ID") != task_id:
            r.error("INVALID commit %s: Task-ID %r, expected %s" % (sha[:12], t.get("Task-ID"), task_id))
    return r


# ================================================================== factory/self-test

def self_test(ctx):
    r = Result("factory/self-test", ctx.head, ["QG03-C04", "QG04-C01"])
    if sync_pr(ctx):
        r.not_applicable = SYNC_NA + "no implementation task"
        return r
    if doc_pr(ctx):
        r.not_applicable = DOC_NA + "no implementation task"
        return r
    ep_id, task_id = ctx.ids()
    path = "docs/selftest/%s/%s.md" % (ep_id, task_id)
    text = show(ctx.repo, ctx.head, path, required=False)
    if text is None:
        r.error("Self-Test Report %s is missing at the head SHA" % path)
        return r
    first = next((l for l in text.splitlines() if l.strip()), "")
    if not re.match(r"^# Self-Test Report – %s / %s\s*$" % (re.escape(ep_id), re.escape(task_id)), first):
        r.error("first heading must be '# Self-Test Report – %s / %s'" % (ep_id, task_id))
    m = re.search(r"^Commit:\s*([0-9a-f]{40})\s*$", text, re.M)
    if not m:
        r.error("'Commit: <full SHA>' line missing")
    else:
        c = m.group(1)
        if not exists_at(ctx.repo, c, ""):
            r.error("Commit %s does not exist in the repository" % c[:12])
        elif not is_ancestor(ctx.repo, c, ctx.head) or is_ancestor(ctx.repo, c, merge_base(ctx.repo, ctx.base, ctx.head)):
            r.error("Commit %s is not a commit of this pull request (must be an ancestor of the head within the PR)"
                    % c[:12])
    sec = {k.upper(): v for k, v in _md_sections(text).items()}
    for name in SECTIONS:
        if name not in sec:
            r.error("section '## %s' is missing" % name)
        elif not sec[name]:
            r.error("section '## %s' is empty" % name)
    hp = sec.get("HAPPY PATH", "")
    if hp and not (re.search(r"```", hp) and re.search(r"(?i)observed", hp)):
        r.error("HAPPY PATH needs an executed command (code block) and 'Observed output'")
    ec = sec.get("EDGE CASES", "")
    rows = [l for l in ec.splitlines() if l.strip().startswith("|") and not re.match(r"^\|\s*-", l.strip())][1:]
    filled = [l for l in rows if len([c for c in l.strip().strip("|").split("|") if c.strip() and c.strip() != "…"]) >= 3]
    if ec and not filled:
        r.error("EDGE CASES needs at least one row with scenario, executed command, and observed result")
    return r


# ================================================================== factory/ci

def ci(ctx):
    r = Result("factory/ci", ctx.head, ["QG04-C02", "QG04-C03", "QG04-C05"])
    cfg = load_yaml(show(ctx.repo, ctx.base, ".factory/ci.yaml"), ".factory/ci.yaml (base)")
    if not isinstance(cfg, dict) or not isinstance(cfg.get("required"), list) or not cfg["required"]:
        r.miss(".factory/ci.yaml on the base branch declares no required jobs")
        return r
    if "ci-run" in ctx.job_results and ctx.job_results["ci-run"] != "success":
        r.error("the CI job concluded %r on the CI platform" % ctx.job_results["ci-run"])
    try:
        res = load_json_file(ctx.ci_results, "CI results")
    except InputError as exc:
        r.miss(str(exc))
        return r
    if res.get("head_sha") != ctx.head:
        r.error("CI results are for %s, not the head SHA (results from another revision are not reused)"
                % res.get("head_sha"))
    jobs = {j.get("name"): j for j in res.get("jobs", []) if isinstance(j, dict)}
    for name in cfg["required"]:
        j = jobs.get(name)
        if j is None:
            r.miss("required job '%s' has no result" % name)
        elif j.get("conclusion") != "success":
            r.error("required job '%s' concluded %r" % (name, j.get("conclusion")))
        else:
            r.note("%s: success" % name)
    return r


# ================================================================== factory/security

def _applicable(ctx, key, label):
    app = ctx.applicability()
    paths = changed_paths(ctx.repo, ctx.base, ctx.head)
    pats = [str(x).casefold() for x in (app.get(key) or [])]
    hits = [p for p in paths if match_any(p.casefold(), pats)]  # macOS paths are case-insensitive (Y-04)
    by_label = label in ctx.labels()
    return bool(hits or by_label), hits, by_label, app


def security(ctx):
    r = Result("factory/security", ctx.head, ["QG06-C01", "QG06-C02", "QG06-C03", "QG06-C04"])
    relevant, hits, by_label, app = _applicable(ctx, "security_relevant_paths", "security-review-required")
    block_sev = [s.lower() for s in app.get("image_block_severities", ["critical", "high"])]
    if "security-scan" in ctx.job_results and ctx.job_results["security-scan"] != "success":
        r.error("the security scan job concluded %r on the CI platform" % ctx.job_results["security-scan"])
    try:
        res = load_json_file(ctx.security_results, "security scan results")
    except InputError as exc:
        r.miss(str(exc))
        res = None
    if res is not None:
        if res.get("head_sha") != ctx.head:
            r.error("security scan results are for %s, not the head SHA" % res.get("head_sha"))
        for scan in ("secret_scan", "dependency_scan"):
            c = (res.get(scan) or {}).get("conclusion")
            if c is None:
                r.miss("%s result missing" % scan)
            elif c != "success":
                r.error("%s concluded %r" % (scan, c))
        base_dir = os.path.dirname(os.path.abspath(ctx.security_results))
        images = res.get("images")
        if images is None:
            r.miss("container image results missing (use an empty list when no image is built)")
        for img in images or []:
            name = img.get("name", "?")
            if not re.match(r"^sha256:[0-9a-f]{64}$", str(img.get("digest", ""))):
                r.error("image %s has no valid digest" % name)
            scan = img.get("scan") or {}
            if scan.get("conclusion") != "success":
                r.error("image %s scan concluded %r" % (name, scan.get("conclusion")))
            counts = {k.lower(): v for k, v in (scan.get("counts") or {}).items()}
            for sev in block_sev:
                if counts.get(sev, 0):
                    r.error("image %s has %d %s vulnerabilities (QG06-C02)" % (name, counts[sev], sev))
            sbom = img.get("sbom")
            if not sbom or not os.path.isfile(os.path.join(base_dir, sbom)):
                r.error("image %s has no SBOM (QG06-C03)" % name)
    if not relevant:
        r.note("security review NOT APPLICABLE: no changed path matches security_relevant_paths and no "
               "'security-review-required' label")
        return r
    r.note("security review required: %s" % (", ".join(hits) if hits else "label security-review-required"))
    ep_id, task_id = ctx.ids()
    text, pub, problems = ev.load_published(ctx.repo, ctx.evidence_ref, ep_id, ctx.head,
                                            ctx.policy.get("qa_identity"), "security-review.json")
    for p in problems:
        r.error(p)
    if text is None:
        r.miss("BLOCKED – awaiting security review for %s" % ctx.head)
        return r
    errs = []
    outcome = ev.validate_verdict(load_json_text(text, "security-review.json"), ep_id, None, ctx.head,
                                  "security-reviewer", errs, what="security-review.json")
    for e in errs:
        r.error(e)
    if outcome in ("FAIL",):
        r.error("security review outcome FAIL")
    elif outcome == "INCONCLUSIVE":
        r.miss("security review outcome INCONCLUSIVE")
    elif outcome == "PASS_WITH_OBSERVATIONS":
        r.observe("security review PASS WITH OBSERVATIONS")
    return r


# ================================================================== factory/qa-decision

def qa_decision(ctx):
    r = Result("factory/qa-decision", ctx.head, ["QG05-C01", "QG05-C02", "QG05-C03", "QG05-C04"])
    if sync_pr(ctx):
        r.not_applicable = SYNC_NA + ("the FCP release was validated by CT-01 … CT-20 (LAB-06 06.9.6) and "
                                      "factory/config-integrity verifies every file against that release")
        return r
    if doc_pr(ctx):
        r.not_applicable = DOC_NA + ("no implementation to assess; the Human Owner's approving review is the "
                                     "acceptance (ADR-0004 §2)")
        return r
    ep_id, task_id = ctx.ids()
    qa_id = ctx.policy.get("qa_identity")
    vtext, pub, problems = ev.load_published(ctx.repo, ctx.evidence_ref, ep_id, ctx.head, qa_id, "qa-verdict.json")
    for p in problems:
        if p.startswith("no publication") or p.startswith("evidence branch"):
            r.miss("BLOCKED – awaiting QA evidence for %s" % ctx.head)
        else:
            r.error(p)
    if vtext is None:
        if not r.missing:
            r.miss("BLOCKED – awaiting QA evidence for %s (qa-verdict.json missing)" % ctx.head)
        return r
    r.note("publication commit %s on %s" % (pub[:12], ctx.evidence_ref))
    path = ev.evidence_path(ep_id, ctx.head)
    mtext = show(ctx.repo, ctx.evidence_ref, path + "/manifest.yaml", required=False)
    errs = []
    if mtext is None:
        errs.append("manifest.yaml missing (A-07)")
        manifest = {}
    else:
        manifest = load_yaml(mtext, "manifest.yaml") or {}
        ev.validate_manifest(manifest, ep_id, ctx.head, errs)
        for ref in ev.referenced_artifacts(manifest):
            if not exists_at(ctx.repo, ctx.evidence_ref, "%s/%s" % (path, ref)):
                errs.append("manifest references missing artifact %s" % ref)
    outcome = ev.validate_verdict(load_json_text(vtext, "qa-verdict.json"), ep_id, task_id, ctx.head,
                                  "independent-qa", errs)
    if outcome and manifest and ev.normalize_outcome(manifest.get("qa_outcome")) != outcome:
        errs.append("manifest qa_outcome %r differs from verdict outcome %s" % (manifest.get("qa_outcome"), outcome))
    for e in errs:
        r.error(e)
    if outcome == "FAIL":
        r.error("QA outcome FAIL")
    elif outcome == "INCONCLUSIVE":
        r.miss("QA outcome INCONCLUSIVE")
    elif outcome == "PASS_WITH_OBSERVATIONS":
        r.observe("QA outcome PASS WITH OBSERVATIONS (observations tracked)")
    return r


# ================================================================== factory/model-validation

COMPARATORS = {"<=": lambda v, t: v <= t, "<": lambda v, t: v < t, ">=": lambda v, t: v >= t,
               ">": lambda v, t: v > t, "==": lambda v, t: v == t}


def model_validation(ctx):
    r = Result("factory/model-validation", ctx.head, ["QG05M-C01", "QG05M-C02"])
    relevant, hits, by_label, _ = _applicable(ctx, "model_change_paths", "model-change")
    if not relevant:
        r.not_applicable = "no changed path matches model_change_paths and no 'model-change' label"
        return r
    r.note("model validation required: %s" % (", ".join(hits) if hits else "label model-change"))
    ttext = show(ctx.repo, ctx.base, ".factory/model-thresholds.yaml", required=False)
    if ttext is None:
        r.miss("approved thresholds .factory/model-thresholds.yaml missing on the base branch "
               "(thresholds are never inferred)")
        return r
    thresholds = load_yaml(ttext, ".factory/model-thresholds.yaml (base)") or {}
    if not thresholds.get("approved_by"):
        r.miss("model thresholds have no Human Owner approval reference (approved_by)")
    tmetrics = thresholds.get("metrics") or []
    if not tmetrics:
        r.miss("no approved threshold metrics")
    ep_id, _ = ctx.ids()
    text, pub, problems = ev.load_published(ctx.repo, ctx.evidence_ref, ep_id, ctx.head,
                                            ctx.policy.get("qa_identity"), "model-validation.yaml")
    for p in problems:
        (r.miss if p.startswith(("no publication", "evidence branch")) else r.error)(p)
    if text is None:
        r.miss("model-validation.yaml for %s not published" % ctx.head)
        return r
    report = load_yaml(text, "model-validation.yaml") or {}
    errs = []
    for f in ev.MODEL_FIELDS:
        if f not in report:
            errs.append("model-validation.yaml lacks '%s'" % f)
    if report.get("commit_sha") != ctx.head:
        errs.append("model-validation.yaml names %s, not the head SHA" % report.get("commit_sha"))
    measured = {m.get("name"): m for m in report.get("metrics") or [] if isinstance(m, dict)}
    computed_pass = True
    for t in tmetrics:
        name, comp, limit = t.get("name"), t.get("comparison"), t.get("threshold")
        if comp not in COMPARATORS or not isinstance(limit, (int, float)):
            errs.append("approved threshold for %s is malformed" % name)
            computed_pass = False
            continue
        m = measured.get(name)
        if m is None or not isinstance(m.get("value"), (int, float)):
            r.miss("metric %s has no measured numeric value" % name)
            computed_pass = False
            continue
        ok = COMPARATORS[comp](m["value"], limit)
        computed_pass &= ok
        (r.note if ok else r.error)("%s = %s (approved %s %s): %s" % (name, m["value"], comp, limit,
                                                                     "pass" if ok else "FAIL"))
    stated = str(report.get("result", "")).upper()
    if stated and stated != ("PASS" if computed_pass else "FAIL"):
        errs.append("report result %s is inconsistent with the recomputed result" % stated)
    for e in errs:
        r.error(e)
    return r


# ================================================================== factory/config-integrity

def config_integrity(ctx):
    r = Result("factory/config-integrity", ctx.head, ["CFG-SEC-03", "LAB-06 06.2.5", "LAB-09 09.6.5"])
    lock_text = show(ctx.repo, ctx.head, LOCK_PATH, required=False)
    if lock_text is None:
        r.error("%s missing" % LOCK_PATH)
        return r
    lock = load_json_text(lock_text, LOCK_PATH)
    for k in ("fcp_version", "source_commit", "files", "generated"):
        if k not in lock:
            r.error("%s lacks '%s'" % (LOCK_PATH, k))
    if r.errors:
        return r
    if not ctx.factory:
        r.miss("trusted factory repository not provided")
        return r
    try:
        release = FCPRelease(ctx.factory, lock["source_commit"])
    except InputError as exc:
        r.error("pinned FCP source commit %s is not valid: %s" % (str(lock["source_commit"])[:12], exc))
        return r
    if release.version != lock["fcp_version"]:
        r.error("lock pins FCP %s but the source commit contains FCP %s" % (lock["fcp_version"], release.version))
    if not release.released:
        r.error("FCP %s at %s is not a released version" % (release.version, release.commit[:12]))
    r.note("FCP %s from %s" % (release.version, release.commit[:12]))

    expected = release.hashes()
    if lock["files"] != expected:
        r.error("factory.lock file list or hashes differ from the FCP release")
    tree = set(tree_paths(ctx.repo, ctx.head))
    for path, digest in expected.items():
        data = _blob(ctx.repo, ctx.head, path)
        if data is None:
            r.error("FCP file missing: %s" % path)
        elif sha256_bytes(data) != digest:
            r.error("FCP file modified: %s" % path)

    # Case variants, symbolic links and submodules in governed areas (SEC-FCP-0.2.1 Y-01, Y-02):
    # on macOS .Claude/ is .claude/, and Claude Code follows links that the checks below would not read.
    # Agent and GitHub control files exist only at their root locations (SEC-FCP-0.2.1 Z-01, Z-03):
    # Claude Code also loads nested .claude/ folders, CLAUDE.md, CLAUDE.local.md, AGENTS.md, .mcp.json.
    for mode, path in tree_entries(ctx.repo, ctx.head):
        low = path.casefold()
        parts = low.split("/")
        governed = parts[0] in CONTROL_DIRS or any(x in CONTROL_DIRS for x in parts) or \
            parts[-1] in CONTROL_NAMES
        if not governed:
            continue
        if mode in ("120000", "160000"):
            r.error("symbolic link or submodule in a governed area: %s" % path)
        elif any(x in CONTROL_DIRS for x in parts[1:]) or parts[0] in CONTROL_DIRS and \
                not path.startswith((".claude/", ".github/")):
            r.error("agent or GitHub control folder outside the repository root, or with a different letter "
                    "case: %s" % path)
        elif parts[-1] in CONTROL_NAMES and path not in CONTROL_ALLOWED:
            r.error("agent control file outside its root location: %s (allowed: %s)"
                    % (path, ", ".join(sorted(CONTROL_ALLOWED))))

    # Unauthorized additions inside FCP-owned directories
    for path in sorted(tree):
        if path in expected or not path.startswith(".claude/"):
            continue
        if path.startswith((".claude/agents/", ".claude/hooks/", ".claude/profiles/")):
            r.error("unauthorized addition in a factory-owned directory: %s" % path)
        elif path.startswith(".claude/rules/"):
            if not re.search(r"^# P-\d+", show(ctx.repo, ctx.head, path) or "", re.M):
                r.error("project rule %s must be a P-xx rule" % path)
        elif path.startswith(".claude/skills/") and path.casefold().endswith("skill.md"):
            fm = front_matter(show(ctx.repo, ctx.head, path))
            if "allowed-tools" in fm or "hooks" in fm:
                r.error("project skill %s uses allowed-tools or hooks (LAB-06 06.5.4)" % path)
        elif path not in (GENERATED_SETTINGS, LOCK_PATH, ".claude/CLAUDE.factory.md") and \
                not path.startswith(".claude/skills/"):
            r.error("unexpected file in .claude/: %s" % path)

    # Workflows: only FCP workflows may produce factory/* checks (all share the GitHub Actions source)
    for path in sorted(tree):
        if path.startswith(".github/workflows/") and path not in expected:
            if "factory/" in (show(ctx.repo, ctx.head, path, required=False) or ""):
                r.error("non-factory workflow %s mentions a factory/* check name" % path)

    # Generated settings
    ptext = show(ctx.repo, ctx.head, ".factory/project-settings.json", required=False)
    if ptext is None:
        r.error(".factory/project-settings.json missing")
        project = {}
    else:
        project = load_json_text(ptext, "project-settings.json")
        for e in check_project_settings(project):
            r.error("project-settings.json: " + e)
    stext = show(ctx.repo, ctx.head, GENERATED_SETTINGS, required=False)
    if stext is None:
        r.error("%s missing" % GENERATED_SETTINGS)
    else:
        try:
            actual = json.loads(stext)
            if actual != render_settings(release.baseline, project):
                r.error("%s differs from the FCP baseline merged with project-settings.json "
                        "(run factory-sync render-settings)" % GENERATED_SETTINGS)
        except ValueError:
            r.error("%s is not valid JSON" % GENERATED_SETTINGS)
        if lock["generated"].get(GENERATED_SETTINGS) != sha256_bytes(stext.encode("utf-8")):
            r.error("hash of %s does not match factory.lock" % GENERATED_SETTINGS)

    # Instructions import, governed files
    cm = show(ctx.repo, ctx.head, "CLAUDE.md", required=False)
    if cm is None or next((l.strip() for l in cm.splitlines() if l.strip()), "") != IMPORT_LINE:
        r.error("CLAUDE.md must begin with '%s'" % IMPORT_LINE)
    for f in (".factory/applicability.yaml", ".factory/size-exclusions", ".factory/ci.yaml", ".github/CODEOWNERS"):
        if f not in tree:
            r.error("required governed file missing: %s" % f)
    co_raw = _blob(ctx.repo, ctx.head, ".github/CODEOWNERS") or b""
    owner = ctx.policy.get("human_owner")
    # Read it the way GitHub does: lines split on \n only. Plain ASCII without CR or other control
    # characters and a small size, so that no reader sees different lines (SEC-FCP-0.2.1 AA-01, AA-02).
    if len(co_raw) > 4096 or any(b > 126 or (b < 32 and b != 10) for b in co_raw):
        r.error("CODEOWNERS must be plain ASCII text under 4 KB without carriage returns or control characters")
    co = co_raw.decode("ascii", errors="replace")
    rules = [l.strip(" ") for l in co.split("\n") if l.strip(" ") and not l.strip(" ").startswith("#")]
    if rules != ["* @%s" % owner]:
        # any further line could take paths away from the Human Owner (SEC-FCP-0.2.1 Z-07)
        r.error("CODEOWNERS must contain exactly one rule, '* @%s' (found %d rule lines)" % (owner, len(rules)))

    # FCP-owned changes only through factory-sync (ID-SYNC)
    if ctx.pr:
        changed = changed_paths(ctx.repo, ctx.base, ctx.head)
        fcp_changes = [p for p in changed if p in expected or p in (LOCK_PATH, GENERATED_SETTINGS)]
        if fcp_changes:
            author = ctx.pr.get("author")
            if author != ctx.policy.get("sync_login"):
                r.error("FCP-owned files changed by %r; only the factory-sync identity may change them: %s"
                        % (author, ", ".join(fcp_changes[:5])))
            else:
                r.note("FCP update by %s" % author)
    return r


def _blob(repo, ref, path):
    import subprocess
    p = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (ref, path)], capture_output=True)
    return p.stdout if p.returncode == 0 else None


CHECKS = {
    "factory/pr-hygiene": pr_hygiene,
    "factory/self-test": self_test,
    "factory/ci": ci,
    "factory/security": security,
    "factory/qa-decision": qa_decision,
    "factory/model-validation": model_validation,
    "factory/config-integrity": config_integrity,
}


def run(name, ctx):
    """Run one check. Any unexpected error is BLOCKED (fail closed)."""
    fn = CHECKS[name]
    try:
        return fn(ctx)
    except InputError as exc:
        r = Result(name, ctx.head, [])
        r.miss(str(exc))
        return r
    except Exception as exc:  # noqa: BLE001
        r = Result(name, ctx.head, [])
        r.miss("gatekeeper error: %s: %s" % (type(exc).__name__, exc))
        return r
