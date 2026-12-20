# ADR-0004: Lifecycle Document Pull Requests (Charter, S1, S2)

| Field | Value |
|---|---|
| Status | Accepted (Human Owner, 20 December 2026) |
| Date | 20 December 2026 |
| Decider | Human Owner |
| Origin | Pilot qts-pilot-fx, findings F-05 … F-08 (`docs/validation/PILOT-qts-pilot-fx.md`) |
| Affects | LAB-04 (S1, S2), LAB-05 (AP-1, AP-2), LAB-06 (AG-02, AG-03, HK-04 `deliverable_check`), LAB-07 §07.5.2, LAB-09 §09.4.5, `PILOT_RUNBOOK.md` Phase 2 |

## Context

The first live run of Phase 2 (20 December 2026) showed that FCP 0.2.0 defines a complete path to `main` only for two kinds of change: FCP distribution PRs by ID-SYNC (ADR-0003) and task PRs at S4 (EP authorised, task READY, approved specification, Self-Test Report). The documents that must exist *before* S4 have no path:

- **F-05** — `factory/pr-hygiene` blocks a Project Charter PR (LAB-09 §09.4.5) and a specification PR (S1), which cannot link to an approved specification because it is the one being approved. R-MAIN has no bypass actor.
- **F-07** — `spec-analyst` (and, by the same pattern, `solution-architect`) has no Bash: it can write its deliverable but cannot branch, commit, push, or read the EP issue.
- **F-08** — Branch convention A-01 (`ep-NNNN/task-NNNN-<slug>`) needs a TASK-ID, but tasks exist only from S3.
- **F-06** (tooling, same release) — `agent_session.sh` fails on its second run in a clone (`credential.https://github.com.helper` has two values).

## Proposed decision

### 1. A third PR class: lifecycle document PR

| Kind | Branch | Title | Allowed changed paths | Preconditions |
|---|---|---|---|---|
| Charter | `charter/<slug>` | `charter: <summary>` | `docs/charter/**` | Author is the Human Owner |
| Specification (S1) | `ep-NNNN/spec-<slug>` | `[<EP-ID>] spec: <summary>` | `docs/specs/<EP-ID>/**` | Linked EP (`EP: #n`) authorised by the Human Owner (AP-0) |
| Architecture (S2) | `ep-NNNN/arch-<slug>` | `[<EP-ID>] arch: <summary>` | `docs/architecture/**`, `docs/adr/**` | AP-0, and an approved specification for the EP on the base branch (AP-1) |

For this class `factory/pr-hygiene` checks the branch, title, path set, and preconditions above instead of task, Self-Test Report, and specification link; `factory/self-test` and `factory/qa-decision` are NOT APPLICABLE with a stated reason (ADR-0003 pattern). The other checks run unchanged. The class is recognised only when **every** changed path is inside the allowed set; one path outside it makes the PR an ordinary task PR.

### 2. Approval is the Human Owner's merge of an approved document

The approval point (AP-1, AP-2, Charter baseline) is recorded by the Human Owner setting `status: approved` in the document's front matter and merging. CODEOWNERS makes the Human Owner the required reviewer of `docs/charter/**`, `docs/specs/**`, `docs/architecture/**`, `docs/adr/**`. Open question for the decider: should the gatekeeper also verify that the commit setting `status: approved` is authored by the Human Owner?

### 3. Document roles may commit their own deliverables

`spec-analyst` and `solution-architect` receive a restricted Bash allowance, enforced by `guard_bash` (HK-02): `git switch -c`, `git add`, `git commit`, `git push` on their own branch class only, and read-only `gh issue view` / `gh issue list`. No other commands. Alternative considered: Orchestrator commits on their behalf — rejected because the Orchestrator's write scope is `docs/plans/**` and the commit would misattribute the deliverable.

### 4. Tooling fix

`agent_session.sh`: reset the credential helper with `git config --replace-all … ""` (F-06).

## Consequences

- Charter, specification, and architecture reach `main` through the gates with no ruleset bypass; pilot deviation D-01 is not needed.
- Requires: gatekeeper and `deliverable_check` changes, agent definition changes, guard_bash allowlist, tests in `tests/tools/` and `tests/config/`, CT re-run for affected hooks, security review of the Bash allowance, FCP 0.2.1 release and `factory-sync upgrade` of `qts-pilot-fx`.
- LAB-04/05/07/09 revision records and `PILOT_RUNBOOK.md` Phase 2 updated to name the branch and title forms.
