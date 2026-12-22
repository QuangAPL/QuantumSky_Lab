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

## [FCP 0.2.1] — released 22 December 2026 (pilot project only)

Approved by the Human Owner on 22 December 2026. Implements ADR-0004 (lifecycle document pull requests) after pilot findings F-05 … F-09.

- Gatekeeper: third PR class for the Project Charter (`charter/<slug>`), specification (`ep-NNNN/spec-<slug>`), and architecture (`ep-NNNN/arch-<slug>`). `factory/pr-hygiene` checks author (ID-DEV), title, document area, AP-0 (spec, arch), an approved specification on the base (arch), `status: approved` on every changed document, and the Human Owner's approving review at the head SHA; `factory/self-test` and `factory/qa-decision` are NOT APPLICABLE.
- `pr_context.py` records PR reviews; `factory-gatekeeper.yml` also runs on `pull_request_review` (submitted, dismissed).
- R-MAIN: `require_last_push_approval: false` (sole Human Owner; stale approvals are still dismissed on push).
- Agents AG-02 spec-analyst, AG-03 solution-architect, AG-09 documentation-engineer gain a restricted Bash (HK-02 allowlist: read-only inspection; branch, add, commit, push on their own branch class; `gh issue view|list|comment`, `gh pr create|view|list|checks|status|diff`; no shell writes, no command substitution).
- HK-03: `docs/charter/**` is an approvable document (agents cannot set or edit `status: approved`).
- R-06 Git Workflow: branch and title forms for lifecycle documents.
- `tools/github/agent_session.sh` is re-runnable (F-06).
- Tests: tool tests 64/64 (+7), hook-level suite 72/72 (+28, CT-21).
- `factory-sync adopt|upgrade --commit` refuses, before changing any file, a dirty working tree or an existing `factory/fcp-<version>` branch (CT-20 finding F-10); `make_sandbox.py` rejects option-like arguments. Tool tests 66/66.
- CT-20 rollback 0.2.1 → 0.2.0 → 0.2.1 passed (21 December 2026); live runbook §6 for the document roles (CT-21L, 19 scenarios pre-checked at hook level).
- LAB-04, LAB-05, LAB-06, LAB-07, LAB-09 at version 1.1 with ADR-0004 applied and revision records.
- Security review SEC-FCP-0.2.1, six independent rounds (`docs/validation/SEC-FCP-0.2.1*.md`). Resulting changes: document roles run only git/gh workflow commands under a strict grammar and read files with Read/Grep/Glob; HK-03 matches paths case-insensitively, governs Git control files, judges the exact resulting text, and accepts lifecycle documents only with canonical front matter that is not approved; the gatekeeper reads status only from canonical front matter, refuses lifecycle documents and Git control files in task PRs, and requires the PR's own EP specification; more Read deny rules; `MultiEdit` covered by HK-03. Hook-level suite 185/185, tool tests 68/68.
- Migration: lifecycle documents must use canonical front matter (`---`, `status: <word>` and `key: value` lines with plain values, `---`) before a project's next task PR.
- Security review rounds 7–10: git paths parsed with `-z`; config-integrity case-insensitive, no links or submodules in governed areas, agent control folders and files (`.claude`, `.github`, `CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`, `.mcp.json`, `CODEOWNERS`) only at their root locations; CODEOWNERS exactly `* @owner` in plain ASCII; per-file text-mode secret scan; case-insensitive security-relevant paths. Live CT of the document roles passed (CT-21L). Hook-level 201/201, tools 78/78.
- Migration for projects on 0.2.0: `factory-sync upgrade` pull request by ID-SYNC, then `apply_rulesets.py` for R-MAIN (`require_last_push_approval: false`); lifecycle documents must use canonical front matter.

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
