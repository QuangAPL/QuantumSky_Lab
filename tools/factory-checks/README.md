# factory-checks — the gatekeeper

Deterministic code behind the seven required status checks (LAB-06 H-05, LAB-07 §07.6). No check is decided by a model. Each check reports **OPEN** (GitHub conclusion `success`) or **BLOCKED** (`failure`), never `neutral` or `skipped`; anything it cannot determine is BLOCKED.

```bash
python3 tools/factory-checks/gatekeeper.py all --repo PROJECT --base main --head <SHA> \
    --pr pr.json --ci-results ci-results.json --security-results security-results.json
```

| Check | Reads | OPEN when |
|---|---|---|
| `factory/pr-hygiene` | PR context, commits, base spec, `.factory/size-exclusions` (base) | Branch, title, EP authorization by the Human Owner, task state, approved spec on base, scope, Self-Test link, size rule, trailers on every commit |
| `factory/self-test` | `docs/selftest/<EP>/<TASK>.md` at head | Exact heading, `Commit:` inside the PR, four non-empty sections, executed commands with observed results |
| `factory/ci` | `.factory/ci.yaml` (base), CI results file | Every required job succeeded for the head SHA |
| `factory/security` | Scan results file, `.factory/applicability.yaml` (base), evidence branch | Secret and dependency scans pass; every image has a digest, a passing scan below the blocking severities, and an SBOM; when security-relevant (paths or label), a security review by `security-reviewer` for the head SHA |
| `factory/qa-decision` | `factory/evidence` | Verdict and manifest for the head SHA, published in one append-only commit by the QA identity, consistent, outcome PASS or PASS WITH OBSERVATIONS (decision recomputed) |
| `factory/model-validation` | `.factory/model-thresholds.yaml` (base), evidence branch | Not applicable, or every approved threshold met by the published report |
| `factory/config-integrity` | `.claude/factory.lock`, this factory repository | Pinned FCP is a released version; every FCP file matches the release; no unauthorized additions; settings equal baseline + policy-compliant project additions; CLAUDE.md import; governed files; FCP changes only by ID-SYNC |

Inputs from untrusted jobs (`run_ci_jobs.py` output, scan results) are data: they must name the head SHA. Rules, thresholds, and applicability always come from the base branch; expected FCP hashes come from this repository.

`pr.json` (built from the GitHub event and API in step 6):

```json
{"title": "[EP-X-0001][TASK-0001] ...", "body": "...", "author": "labfactory-dev[bot]",
 "head_ref": "ep-0001/task-0001-slug", "head_sha": "<sha>", "labels": [],
 "ep": {"id": "EP-X-0001", "authorized_label_actor": "QuangAPL"},
 "task": {"id": "TASK-0001", "ep_id": "EP-X-0001", "state": "READY"}}
```

Supporting tools: `pr_context.py` builds `pr.json` from the GitHub event and API (PR body lines `EP: #n` and `Task: #m`; EP authorization = last actor who applied `ep-authorized`); `run_ci_jobs.py` and `scan_security.py` run in untrusted jobs and produce data; the gatekeeper also requires the platform-recorded job conclusion (`--job-result ci-run=success`) so that a forged results file cannot pass.

Identities and the Human Owner login are in `policy.json`. Tests: `python3 -m unittest discover -s tests/tools` (56 scenarios: CIT-01–CIT-09, CIT-11, CIT-16, QA evidence rules, ADR-0003, workflow and ruleset structure).

FCP distribution pull requests by ID-SYNC are handled by ADR-0003: pr-hygiene, self-test, and qa-decision conclude NOT APPLICABLE only when author, branch, commit authorship, and paths all verify.
