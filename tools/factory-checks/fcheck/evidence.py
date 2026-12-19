"""Evidence on the protected branch factory/evidence (LAB-06 A-05..A-07, LAB-07 07.4.4, 07.7).

Used by the gatekeeper (read and verify) and by factory-sync publish-evidence
(validate before publishing). The gatekeeper never trusts the decision fields
written by an agent; it recomputes them.
"""
import re
import subprocess

from .common import decision_for, git, identity_matches, normalize_outcome, show

MANIFEST_FIELDS = ("ep_id", "commit_sha", "ci_run", "qa_outcome", "test_cases", "reproduction_steps",
                   "screenshots_and_logs", "environment", "test_data", "known_limitations", "untested_scenarios")
VERDICT_FIELDS = ("ep_id", "task_id", "commit_sha", "outcome", "gate_decision", "evaluator_role",
                  "session_id", "evaluated_at", "findings", "observations")
SECURITY_FIELDS = ("ep_id", "commit_sha", "outcome", "gate_decision", "evaluator_role", "findings")
MODEL_FIELDS = ("ep_id", "commit_sha", "model", "datasets", "metrics")

# Sensitive-data patterns for the publication scan (LAB-07 07.7.5). Conservative by design.
SENSITIVE = [
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})\b")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}")),
    ("generic secret assignment", re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"]?[^\s'\"<>]{8,}")),
    ("payment card number", re.compile(r"\b(?:4\d{3}|5[1-5]\d{2}|3[47]\d{2})[ -]?\d{4}[ -]?\d{4}[ -]?\d{1,4}\b")),
    ("Vietnamese citizen ID (12 digits)", re.compile(r"(?<!\d)0\d{11}(?!\d)")),
]


def evidence_path(ep_id, sha):
    return "evidence/%s/%s" % (ep_id, sha)


def provenance(repo, ref, path, qa_identity):
    """Verify append-only publication by the QA identity (LAB-07 07.4.4, 07.7.6 step 5).

    Returns (first_publication_commit, problems). Every file under `path` must have been
    added by a commit authored by the QA identity and never modified or deleted afterwards.
    QA, security review, and model validation may publish to the same SHA directory in
    separate commits, each adding new files only.
    """
    out = git(repo, "log", "--format=%x1e%H%x00%an%x00%ae", "--name-status", "--no-renames", ref, "--", path)
    records = [r for r in out.split("\x1e") if r.strip()]
    problems = []
    if not records:
        return None, ["no publication found at %s:%s" % (ref, path)]
    head, *changes = records[-1].strip("\n").split("\n")
    sha, name, email = head.split("\x00")
    for rec in records:
        lines = rec.strip("\n").split("\n")
        for ch in lines[1:]:
            if ch and not ch.startswith("A\t"):
                problems.append("evidence file modified or deleted after publication (append-only violated): %s"
                                % ch.replace("\t", " "))
    for rec in records:
        _, n, e = rec.strip("\n").split("\n")[0].split("\x00")
        if not identity_matches(qa_identity, n, e):
            problems.append("evidence committed by '%s <%s>', not by the QA identity" % (n, e))
    return sha, problems


def read_text(repo, ref, path):
    return show(repo, ref, path, required=False)


def check_sha_binding(data, sha, what, errors):
    if not isinstance(data, dict):
        errors.append("%s is not a mapping" % what)
        return
    if data.get("commit_sha") != sha:
        errors.append("%s names commit %s, not the head SHA %s" % (what, data.get("commit_sha"), sha))


def validate_manifest(m, ep_id, sha, errors, require_publication=True):
    if not isinstance(m, dict):
        errors.append("manifest.yaml is not a mapping")
        return
    for f in MANIFEST_FIELDS:
        if f not in m:
            errors.append("manifest.yaml lacks required field '%s' (A-07)" % f)
    if m.get("ep_id") != ep_id:
        errors.append("manifest ep_id %r does not match %s" % (m.get("ep_id"), ep_id))
    check_sha_binding(m, sha, "manifest.yaml", errors)
    if not isinstance(m.get("test_cases"), list) or not m.get("test_cases"):
        errors.append("manifest.yaml has no test cases")
    if require_publication:
        pub = m.get("publication")
        if not isinstance(pub, dict) or not pub.get("run_id"):
            errors.append("manifest.yaml lacks publication.run_id (QA publish workflow run)")


def validate_verdict(v, ep_id, task_id, sha, role, errors, what="qa-verdict.json"):
    if not isinstance(v, dict):
        errors.append("%s is not an object" % what)
        return None
    fields = VERDICT_FIELDS if what == "qa-verdict.json" else SECURITY_FIELDS
    for f in fields:
        if f not in v:
            errors.append("%s lacks required field '%s'" % (what, f))
    if v.get("ep_id") != ep_id:
        errors.append("%s ep_id %r does not match %s" % (what, v.get("ep_id"), ep_id))
    if task_id and "task_id" in v and v.get("task_id") != task_id:
        errors.append("%s task_id %r does not match %s" % (what, v.get("task_id"), task_id))
    check_sha_binding(v, sha, what, errors)
    if v.get("evaluator_role") != role:
        errors.append("%s evaluator_role is %r, expected %r" % (what, v.get("evaluator_role"), role))
    outcome = normalize_outcome(v.get("outcome"))
    if outcome is None or outcome == "NOT_APPLICABLE":
        errors.append("%s outcome %r is not one of PASS, PASS_WITH_OBSERVATIONS, FAIL, INCONCLUSIVE"
                      % (what, v.get("outcome")))
        return None
    if v.get("gate_decision") != decision_for(outcome):
        errors.append("%s gate_decision %r is inconsistent with outcome %s (recomputed: %s)"
                      % (what, v.get("gate_decision"), outcome, decision_for(outcome)))
    if outcome == "FAIL" and not v.get("findings"):
        errors.append("%s outcome FAIL without findings (QG05-C05)" % what)
    return outcome


def referenced_artifacts(manifest):
    refs = []
    if isinstance(manifest.get("reproduction_steps"), str):
        refs.append(manifest["reproduction_steps"])
    for item in manifest.get("screenshots_and_logs") or []:
        if isinstance(item, str):
            refs.append(item)
    return refs


def scan_sensitive(text):
    hits = []
    for label, rx in SENSITIVE:
        if rx.search(text):
            hits.append(label)
    return hits


def load_published(repo, ref, ep_id, sha, qa_identity, filename):
    """Return (text or None, publication_commit or None, problems)."""
    path = evidence_path(ep_id, sha)
    if subprocess.run(["git", "-C", repo, "rev-parse", "--verify", "--quiet", ref],
                      capture_output=True).returncode != 0:
        return None, None, ["evidence branch '%s' not found" % ref]
    pub, problems = provenance(repo, ref, path, qa_identity)
    if pub is None:
        return None, None, problems
    return read_text(repo, ref, path + "/" + filename), pub, problems
