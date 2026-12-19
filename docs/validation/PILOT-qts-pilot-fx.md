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

Pending.
