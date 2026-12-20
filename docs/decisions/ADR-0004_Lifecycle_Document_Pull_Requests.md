# ADR-0004: Lifecycle Document Pull Requests (Charter, S1, S2)

| Field | Value |
|---|---|
| Status | Accepted (Human Owner, 20 December 2026); **amended** the same day after F-09 (Human Owner approved) |
| Date | 20 December 2026 |
| Decider | Human Owner |
| Origin | Pilot qts-pilot-fx, findings F-05 … F-09 (`docs/validation/PILOT-qts-pilot-fx.md`) |
| Affects | LAB-04 (S1, S2), LAB-05 (AP-1, AP-2), LAB-06 (AG-02, AG-03, AG-09, HK-02, HK-03), LAB-07 §07.4 (R-MAIN), §07.5.2, LAB-09 §09.4.5, R-06, `PILOT_RUNBOOK.md` Phase 2 |

## Context

The first live run of Phase 2 (20 December 2026) showed that FCP 0.2.0 defines a complete path to `main` only for two kinds of change: FCP distribution PRs by ID-SYNC (ADR-0003) and task PRs at S4 (EP authorised, task READY, approved specification, Self-Test Report). The documents that must exist *before* S4 have no path:

- **F-05** — `factory/pr-hygiene` blocks a Project Charter PR (LAB-09 §09.4.5) and a specification PR (S1), which cannot link to an approved specification because it is the one being approved. R-MAIN has no bypass actor.
- **F-07** — `spec-analyst` (and, by the same pattern, `solution-architect`) has no Bash: it can write its deliverable but cannot branch, commit, push, or read the EP issue.
- **F-08** — Branch convention A-01 (`ep-NNNN/task-NNNN-<slug>`) needs a TASK-ID, but tasks exist only from S3.
- **F-09** — R-MAIN requires an approving code-owner review with `require_last_push_approval`, and the Human Owner is the only code owner. A PR authored by the Human Owner can never be approved (GitHub forbids self-approval), and a commit he pushes to an agent PR voids his own approval.
- **F-06** (tooling, same release) — `agent_session.sh` fails on its second run in a clone (`credential.https://github.com.helper` has two values).

## Decision (as amended)

**Principle: factory identities author every pull request; the Human Owner approves by review.**

### 1. A third PR class: lifecycle document PR

| Kind | Branch | Title | Allowed changed paths | Author (`Agent-Role`) | Preconditions |
|---|---|---|---|---|---|
| Charter | `charter/<slug>` | `charter: <summary>` | `docs/charter/**` | ID-DEV (`documentation-engineer`) | — |
| Specification (S1) | `ep-NNNN/spec-<slug>` | `[<EP-ID>] spec: <summary>` | `docs/specs/<EP-ID>/**` | ID-DEV (`spec-analyst`) | AP-0 on the linked EP (`EP: #n`) |
| Architecture (S2) | `ep-NNNN/arch-<slug>` | `[<EP-ID>] arch: <summary>` | `docs/architecture/**`, `docs/adr/**` | ID-DEV (`solution-architect`) | AP-0, and an approved specification for the EP on the base branch (AP-1) |

The class is recognised only when **every** changed path is inside the allowed set; one path outside it makes the PR an ordinary task PR. `factory/self-test` and `factory/qa-decision` are NOT APPLICABLE with a stated reason (ADR-0003 pattern); the other checks run unchanged. Commits without an `Agent-Role` trailer are treated as Human Owner edits (covered by the approving review); a trailer naming another role is INVALID.

The Charter's content is the Human Owner's; the Documentation Engineer only commits it and opens the PR.

### 2. Approval = `status: approved` + the Human Owner's approving review at the head

`factory/pr-hygiene` stays BLOCKED until (a) every changed document has `status: approved` in its front matter and (b) the Human Owner's latest decisive review is APPROVED for the head SHA (from the PR reviews API; a review cannot be forged by a commit). The Human Owner sets the status himself in the PR (agents cannot: HK-03), then approves. The gatekeeper also runs on `pull_request_review` so the check turns green on approval.

R-MAIN changes `require_last_push_approval` to **false**: with a single Human Owner it only prevented him from approving after his own edit. `dismiss_stale_reviews_on_push` stays **true**, so any later agent push voids the approval.

This replaces the open question in the first version (verifying the author of the `status: approved` commit): commit authorship can be forged, a GitHub review cannot.

### 3. Document roles commit their own deliverables

`spec-analyst`, `solution-architect`, and `documentation-engineer` get Bash under an HK-02 allowlist: read-only inspection; `git switch -c`, `add`, `commit`, `push` only on their own branch class (documentation-engineer: `charter/<slug>` and assigned task branches); `gh issue view|list|comment`, `gh pr create|view|list|checks|status|diff`. Refused: any other command, shell file writes (files change only through Write/Edit under HK-03), wrappers, nested shells, command substitution, heredocs. `docs/charter/**` becomes an approvable document in HK-03.

### 4. Tooling fix

`agent_session.sh`: reset the credential helper with `git config --replace-all … ""` (F-06).

## Consequences

- Charter, specification, and architecture reach `main` through the gates with no ruleset bypass; pilot deviation D-01 is not needed.
- The Human Owner must apply the R-MAIN change (`apply_rulesets.py`) in each project.
- Requires: gatekeeper and `deliverable_check` changes, agent definition changes, guard_bash allowlist, tests in `tests/tools/` and `tests/config/`, CT re-run for affected hooks, security review of the Bash allowance, FCP 0.2.1 release and `factory-sync upgrade` of `qts-pilot-fx`.
- LAB-04/05/07/09 revision records and `PILOT_RUNBOOK.md` Phase 2 updated to name the branch and title forms.
