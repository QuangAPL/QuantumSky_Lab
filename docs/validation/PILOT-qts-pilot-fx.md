# Pilot Record — qts-pilot-fx

| Field | Value |
|---|---|
| Repository | `QuangAPL/qts-pilot-fx` (public, personal account, GitHub Free) |
| FCP | 0.2.0 (`0af70b2`) |
| Runbook | `docs/pilot/PILOT_RUNBOOK.md` |
| Status | Phase 1 (onboarding) complete — 19 December 2026; Phase 2 next |

## Phase 1 — Onboarding log (19 December 2026, UTC+07:00)

| Step | Result | Evidence |
|---|---|---|
| B1 | Empty public repository created by the Human Owner | — |
| B2 | `labfactory-sync` installed on the repository only | — |
| B3 | `factory-sync bootstrap` via the factory-sync workflow: initial commit `7af1d59` authored by **labfactory-sync[bot]** | Repository history |
| B4 | R-MAIN (no checks), R-TAG created; R-SRC first **refused** (422, see F-01), created after the fix `70c8299`; 27 labels created | apply_rulesets / apply_labels output |
| B5 | PR #1 "[FCP] adopt FCP 0.2.0" opened by labfactory-sync[bot]; `factory-sync verify` → config-integrity **OPEN** (head `8d7f1e2`), output attached to the PR; Human Owner approved and merged (`fe7ed3a`). Gatekeeper ran on the PR and failed closed (base had no factory.lock), as designed | PR #1 |
| B6 | `labfactory-qa` installed; QA secrets added; R-EVID, R-EVID-LOCK created; R-MAIN updated with the seven required checks (GitHub Actions, integration 15368) | apply_rulesets output |
| B7 | `labfactory-dev` installed; R-SRC updated with ID-DEV | apply_rulesets output |

## GH-00 findings

| ID | Item | Result |
|---|---|---|
| F-01 | App as ruleset bypass actor on a personally owned repository | **Accepted only after the App is installed on the repository** ("Actor … integration must be part of the ruleset source or owner organization"). Rulesets are applied per onboarding stage (bootstrap / protect / agents). ADR-0001 condition 5: satisfied |
| F-02 | Required status checks added through the rulesets API before the checks ever ran in the repository | Accepted (R-MAIN updated at B6) |
| F-03 | Gatekeeper on the FCP adoption PR | Fails closed when the base branch has no factory.lock, as specified; merge allowed because checks were not yet required |
| F-04 | Pull-request workflows run the workflow definition from the PR head | Expected GitHub behaviour; workflow files are FCP-owned (config-integrity), ID-DEV has no Workflows permission, and CODEOWNERS requires the Human Owner. Recorded as a standing residual risk for human-authored PRs |

## Phase 2 — First Engineering Package

### Log (20 December 2026, UTC+07:00)

| Step | Result | Evidence |
|---|---|---|
| Keys | App private keys moved to `~/.config/labfactory/keys/` (0600); duplicate `labfactory-sync` key revoked on GitHub | Human Owner |
| S0 | Request issue #2 opened (form *Request*); Orchestrator session as ID-DEV via `agent_session.sh` created the EP issue `[EP-FX-0001]` with `state:TRIAGED` and 8 clarification questions; Human Owner answered Q1–Q8 as an issue comment | issues #2, EP issue |
| S0 | Hook HK blocked `gh auth` in the agent session; Orchestrator did not work around it | session transcript |
| S0 | Orchestrator escalated: no approved Project Charter in `docs/charter/` | EP issue |

### Defects found in the factory

| ID | Defect | Impact | Disposition |
|---|---|---|---|
| F-05 | The gatekeeper (`factory/pr-hygiene`) knows only two PR classes: FCP distribution by ID-SYNC and task PRs (EP authorised, task READY, approved spec link, Self-Test Report). R-MAIN has no bypass actor. A Human Owner PR that adds the Project Charter (LAB-09 §09.4.5) therefore cannot pass; the same is expected for the S1 specification PR, which cannot link to an approved specification that it is itself approving | Charter → EP → spec cannot enter `main` through the gates (circular dependency) | Human Owner decision (20 Dec 2026): pause Phase 2 at S0 and fix the factory first (FCP 0.2.1, ADR-0004 accepted). The temporary-bypass deviation D-01 was considered and **not used**; the Charter will enter `main` as a lifecycle document PR |
| F-06 | `tools/github/agent_session.sh` is not re-runnable: the first run leaves two values for `credential.https://github.com.helper` (empty reset + `!gh auth git-credential`); the second run fails at `git config credential.https://github.com.helper ""` with "cannot overwrite multiple values with a single value" | Every second agent session in the same clone fails to start | Workaround: `git config --unset-all credential.https://github.com.helper` before each run. Fix for FCP 0.2.1: use `--replace-all` for the reset line |
| F-07 | `spec-analyst` agent has `disallowedTools: Bash`: it can write the specification file but cannot create a branch, commit, push, or read GitHub issues (`gh`). PILOT_RUNBOOK S1 expects it to deliver the specification in a PR | S1 cannot be completed by the Spec Analyst alone | FCP 0.2.1 (ADR-0004 §3): define who commits S1/S2 deliverables (e.g. Orchestrator hand-off, or a restricted git/gh allowance for spec-analyst and solution-architect) |
| F-08 | Branch convention A-01 (`ep-NNNN/task-NNNN-<slug>`, enforced by `deliverable_check.py` and the gatekeeper) requires a TASK-ID, but task issues are created only at S3 (Planning), after S1/S2 | Specification and architecture work has no valid branch name | FCP 0.2.1 (ADR-0004 §1): branch class for S1/S2 deliverables (e.g. `ep-NNNN/spec-<slug>`, `ep-NNNN/arch-<slug>`) together with the F-05 PR class |
| F-09 | R-MAIN requires one approving code-owner review with `require_last_push_approval` and stale-review dismissal, and the Human Owner is the only code owner. GitHub never lets a PR author approve their own PR, so **any PR authored by the Human Owner can never be merged** (e.g. the Charter PR in ADR-0004 §1); and any commit the Human Owner pushes to an agent's PR (e.g. setting `status: approved`) makes his own approval no longer count | ADR-0004 §1 (Charter authored by the Human Owner) and §2 (Human Owner sets `status: approved` in the PR) cannot work as written | Found in the S1–S6 review on 20 Dec 2026 before implementation. Human Owner approved the amendment: factory identities author every PR, the Human Owner approves by review; R-MAIN `require_last_push_approval: false` (ADR-0004 as amended) |

| F-10b | The project template's `.factory/ci.yaml` (factory-sync bootstrap) cannot pass on the GitHub runner: the runner has no `ruff`, `mypy` or `pytest`; `ruff check .` also lints the factory hooks and the checked-out factory tools; `mypy src` (exit 2) and `pytest` (exit 5) fail on a project with no code or tests yet. Not visible at B5 because the seven required checks were enabled only at B6 | `factory/ci` blocks every pull request, including the FCP 0.2.1 upgrade; a PR that fixes `ci.yaml` is itself judged by the base-branch `ci.yaml` | Deviation **D-02** (below). Template fixed in `factory-sync` (tools installed with pinned versions, `src`/`tests` only, empty project passes; failing code and tests still fail) |

### Deviations

| ID | Date | Deviation | Approved by | Record |
|---|---|---|---|---|
| D-01 | 20 Dec 2026 | Temporary R-MAIN bypass for the Charter | — | Considered, **not used** (F-05 fixed by ADR-0004) |
| D-02 | 22 Dec 2026 | R-MAIN set to Disabled for one direct push to `main`: commit `c565fa2` "chore(ci): make the CI jobs runnable on the runner and on an empty project (deviation D-02)", authored by the Human Owner, changing only `.factory/ci.yaml`. R-MAIN re-enabled immediately with `apply_rulesets.py --only R-MAIN` (which also applied ADR-0004's `require_last_push_approval: false`) | Human Owner (22 Dec 2026) | F-10b; the replacement `ci.yaml` was run with `run_ci_jobs.py` before the push: all jobs pass on the empty project, failing code and tests fail |

### FCP 0.2.1 adoption (22 December 2026)

1. First upgrade PR closed and its branch deleted (it was based on the `main` before D-02).
2. `factory-sync` workflow run #4 (upgrade, FCP commit `a77422bf5101353baf7cc2fdb7b0e10a6ddffbfa`) opened PR #5 as labfactory-sync[bot].
3. Seven required checks green; the Human Owner verified the branch locally (`factory-sync verify`: OPEN), approved and merged (`426ecdb`).
4. Post-merge check on `main`: `factory/config-integrity` OPEN, FCP 0.2.1 from `a77422bf5101`.

### Status

Previously paused at S0 (EP-FX-0001 `state:TRIAGED`, Q1–Q8 answered, Charter drafted in `docs/charter/PROJECT_CHARTER.md`, not committed). FCP 0.2.1 released and adopted on 22 December 2026; ready to resume: Charter PR (documentation-engineer) → AP-0 → S1.
