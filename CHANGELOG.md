# Changelog

Release history of the Factory Configuration Package (FCP) and the Project Onboarding Kit (POK). Specification changes are recorded in each LAB document's revision record and in `docs/decisions/`.

## [Unreleased]

### Added
- FCP 0.1.0 in `factory-config/`: `CLAUDE.factory.md`; rules R-01 … R-09; agents AG-01 … AG-09; skills SK-01 … SK-16 with output templates; hooks HK-01 … HK-06 (fail closed); profiles development / review / release / ci; managed settings; GitHub templates (CODEOWNERS, PR template, issue forms, state labels). Model policy: all agents `model: inherit`. Not released until CT-01 … CT-20 pass (LAB-06 §06.9.6).
- ADR-0001: GitHub account model (personal account, public repositories, GitHub Free).
- Repository skeleton: `docs/decisions`, `docs/validation`, `factory-config`, `onboarding-kit`, `tools/factory-sync`, `tools/factory-checks`, `tests/config`, `tests/validation`.

- Configuration test harness in `tests/config/` (sandbox installer, preflight, hook-level suite, live runbook) and the record `docs/validation/CT-FCP-0.1.0.md` (hook level 44/44; live run with Claude Code 2.1.353: 19 PASS, CT-20 not applicable).

- `tools/factory-sync` (bootstrap, adopt, upgrade, verify, render-settings, publish-evidence) and `tools/factory-checks` (gatekeeper for the seven required checks, CI job runner, identity policy), with 35 tests in `tests/tools/`.
- ADR-0002 (accepted): `.factory/ci.yaml` and `.factory/model-thresholds.yaml` as governed project declarations.

- Step 6A – GitHub layer: gatekeeper workflow `factory-config/github/workflows/factory-gatekeeper.yml` (FCP 0.2.0 draft; untrusted ci-run and security-scan jobs, seven-check gate matrix pinned to the base-branch FCP), `pr_context.py`, `scan_security.py` v0.1, platform job-result check against forged result files, rulesets R-MAIN/R-SRC/R-EVID/R-EVID-LOCK/R-TAG with `tools/github/apply_rulesets.py`, factory repository CI, and `docs/setup/GITHUB_SETUP.md`.
- FCP 0.2.0 (draft): gatekeeper workflow installed into projects; PR template gains `EP: #` and `Task: #` link lines.

- Step 6B: `factory-qa` workflow (FCP 0.2.0; prerequisite checks, untrusted Claude assessment at the head SHA, ID-QA publication, gatekeeper re-run), container image build with Trivy scan and Syft SBOM in the gatekeeper (`scan_security.py` 0.2), `factory-sync` workflow in the factory repository (FCP pull requests as ID-SYNC), per-file append-only evidence (QA, security review, and model validation may publish separately), 56 tests.
- ADR-0003 (accepted): gate treatment of FCP distribution pull requests.

- Factory identities created as GitHub Apps on the personal account: labfactory-dev (6299423), labfactory-qa (6299496), labfactory-sync (6299662); recorded in `tools/factory-checks/policy.json`.

### Changed
- LAB-07 PR-01/PR-02 and related references in LAB-08, LAB-09, and LAB-09-POK now allow a personal account and public repositories on GitHub Free (ADR-0001).

## [FCP 0.2.0] — 19 December 2026

Released for the pilot project only. Approved by the Human Owner on 19 December 2026.

- Adds `factory-gatekeeper.yml` (seven required checks) and `factory-qa.yml` (CI assessment, ID-QA publication) to `.github/workflows/`; PR template gains `EP:` / `Task:` link lines.
- `.claude/` content unchanged from 0.1.0 except version strings; hook-level suite 44/44, tool tests 57/57.
- Identities: labfactory-dev, labfactory-qa, labfactory-sync (policy.json).
- Validation of the GitHub layer happens in the pilot (GH-00, LAB-08); security review PASS WITH OBSERVATIONS (`docs/validation/SEC-FCP-0.2.0.md`).

## [FCP 0.1.0] — 19 December 2026

Released for factory-internal use (configuration tests and the pilot). Approved by the Human Owner on 19 December 2026.

- Compatibility: Claude Code ≥ 2.1.295, validated with 2.1.353; Python ≥ 3.8; LAB-01 … LAB-09 1.0.
- Validation: CT-01 … CT-19 PASS, CT-20 not applicable (`docs/validation/CT-FCP-0.1.0.md`).
- Security review: PASS WITH OBSERVATIONS (`docs/validation/SEC-FCP-0.1.0.md`).
- Model policy: all agents `model: inherit`.
- Not for client repositories or production until LAB-07 controls are validated.

## Specification baseline — 19 December 2026
- LAB-01 … LAB-09: 1.0. LAB-09-POK: 0.1.
