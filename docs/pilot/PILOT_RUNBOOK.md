# Pilot Runbook — qts-pilot-fx

Roadmap step 8. First end-to-end run of the factory (LAB-08 validation, LAB-09 onboarding) on a deliberately small product, so that attention stays on the process.

| Field | Value |
|---|---|
| Repository | `QuangAPL/qts-pilot-fx` (public, GitHub Free, ADR-0001) |
| Product | Currency conversion API with a fixed rate table: `POST /convert`, `GET /health`; Python, FastAPI, Docker image; OpenAPI contract |
| FCP | 0.2.0 (factory commit `0af70b2bb5387bbdeb7c0602ce573ee0a8773c16`) |
| Records | `docs/validation/PILOT-qts-pilot-fx.md` (factory repository) and `docs/onboarding/` (project) |

The product requirements are **not** written in advance: producing them is part of the test (Spec Analyst, AP-1).

## Phase 1 — Onboarding (LAB-09 B1–B8)

| Step | Who | Action |
|---|---|---|
| B1 | Human Owner | GitHub → New repository `qts-pilot-fx`, **Public**, **no** README, .gitignore, or license (must be empty) |
| B2 | Human Owner | App `labfactory-sync` → Install App → Only select repositories → `qts-pilot-fx` |
| B3 | ID-SYNC | Factory repo → Actions → **factory-sync** → Run: project `qts-pilot-fx`, command `bootstrap`, title `QTS Pilot FX` |
| B4 | Human Owner | `python3 tools/github/apply_rulesets.py --repo QuangAPL/qts-pilot-fx --stage bootstrap` and `python3 tools/github/apply_labels.py --repo QuangAPL/qts-pilot-fx` |
| B5 | ID-SYNC, Human Owner | factory-sync → Run: `adopt`, fcp_commit `0af70b2bb5387bbdeb7c0602ce573ee0a8773c16`. Clone the PR branch, run `python3 tools/factory-sync/factory_sync.py verify <clone>`, paste the output in the PR, approve, merge |
| B6 | Human Owner | Install `labfactory-qa` on the repository; add secrets `QA_APP_ID`, `QA_APP_PRIVATE_KEY`, `ANTHROPIC_API_KEY` (dedicated, spend-limited); `apply_rulesets.py --stage protect` |
| B7 | Human Owner | Install `labfactory-dev` on the repository; `apply_rulesets.py --stage agents` (adds ID-DEV to R-SRC) |
| B8 | Factory roles | Phase 2 below is the project validation |

GH-00 finding (19 December 2026): on a personally owned repository GitHub accepts a GitHub App as a ruleset bypass actor only after the App is installed on that repository ("Actor … integration must be part of the ruleset source or owner organization"). The stages therefore add each App when it is installed.

Deviation recorded for the pilot: the seven required checks are added to R-MAIN at B6 through the rulesets API without waiting for a verification PR; the first task PR is the verification run (GH-00 confirms that the API accepts check names not yet seen).

## Phase 2 — First Engineering Package

Local sessions act as ID-DEV: `tools/github/agent_session.sh ~/Projects/qts-pilot-fx <role> <labfactory-dev key.pem>`. Every pull request is opened by ID-DEV; the Human Owner approves by review and never authors a pull request to `main` (ADR-0004, FCP ≥ 0.2.1).

0. **Charter** — Documentation Engineer commits the Human Owner's Charter on `charter/project-charter` and opens PR `charter: …`. Human Owner sets `status: approved` in the file (commit in the PR), approves the PR, merges.
1. **S0 Intake** — Human Owner opens a Request issue (form *Request*). Orchestrator session registers it (SK-01), creates the EP issue `[EP-FX-0001] …`. Human Owner answers open questions on the EP issue and applies **`ep-authorized`** (AP-0).
2. **S1 Specification** — Spec Analyst writes `docs/specs/EP-FX-0001/fx-api.md` (`status: draft`) on `ep-0001/spec-fx-api`, opens PR `[EP-FX-0001] spec: …` with `EP: #n`. Human Owner sets `status: approved`, approves, merges (AP-1).
3. **S2 Architecture** — Solution Architect: architecture, OpenAPI contract, ADR on `ep-0001/arch-fx-api`, PR `[EP-FX-0001] arch: …`; same approval (AP-2).
4. **S3 Planning** — Orchestrator creates task issues `[EP-FX-0001][TASK-0001] …` with `state:READY`.
5. **S4 Implementation** — Developer on `ep-0001/task-0001-<slug>`, Self-Test Report, PR with `EP: #n` / `Task: #m`.
6. **S5–S6 Gates** — seven checks run; Human Owner runs **factory-qa** (`independent-qa`, then `security-reviewer`); `factory/qa-decision` and `factory/security` turn OPEN only with published evidence.
7. **S6B Merge** — Human Owner approves (AP-6); R-MAIN enforces checks and code-owner review.

## Phase 3 — Validation record

Record in `docs/validation/PILOT-qts-pilot-fx.md`: every GH-00 item (`docs/setup/GITHUB_SETUP.md` §8), the negative tests attempted live (push to `main` as ID-DEV, evidence push as ID-DEV, forged `factory/ci` status, PR without Self-Test Report), CT-20 rollback (`factory-sync upgrade --fcp b967b15…` then back), timings, and defects found in the factory.
