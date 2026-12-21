# QuantumSky_Lab – Factory Specification Documents

This folder is the **single source of truth** for factory policy and specifications.
Other folders implement these documents; they must not restate them.

All documents in this folder form the **initial baseline** (version 1.0, 19 December 2026) of the factory specification set. LAB-04, LAB-05, LAB-06, LAB-07 and LAB-09 are at version 1.1 (21 December 2026, ADR-0004). The Project Onboarding Kit specification is at version 0.1 until its pilot is complete.

## Document Register

| ID | File | Status | Implemented in |
|---|---|---|---|
| LAB-01 | [LAB-01_FACTORY_ARCHITECTURE.md](LAB-01_FACTORY_ARCHITECTURE.md) | Approved baseline | Whole repository structure |
| LAB-02 | [LAB-02_ENGINEERING_GOVERNANCE.md](LAB-02_ENGINEERING_GOVERNANCE.md) | Baseline for approval | `factory-config/.claude/rules/` (R-01, R-04, R-05) |
| LAB-03 | [LAB-03_AGENT_ORGANIZATION.md](LAB-03_AGENT_ORGANIZATION.md) | Baseline for approval | `factory-config/.claude/agents/`, rule R-02 |
| LAB-04 | [LAB-04_ENGINEERING_WORKFLOW.md](LAB-04_ENGINEERING_WORKFLOW.md) | Baseline for approval | Rule R-03, `factory-config/github/` (issue forms, states) |
| LAB-05 | [LAB-05_QUALITY_GATE_SPECIFICATION.md](LAB-05_QUALITY_GATE_SPECIFICATION.md) | Baseline for approval | `tools/factory-checks/`, rule R-04 |
| LAB-06 | [LAB-06_CLAUDE_CODE_CONFIGURATION.md](LAB-06_CLAUDE_CODE_CONFIGURATION.md) | Baseline for approval | `factory-config/`, `tests/config/` |
| LAB-07 | [LAB-07_GITHUB_AND_CICD.md](LAB-07_GITHUB_AND_CICD.md) | Baseline for approval – implementation pending | `factory-config/github/`, `tools/factory-checks/`, `tools/factory-sync/` |
| LAB-08 | [LAB-08_FACTORY_VALIDATION_SPECIFICATION.md](LAB-08_FACTORY_VALIDATION_SPECIFICATION.md) | Baseline for approval – execution pending | `tests/validation/`, `docs/validation/` |
| LAB-09 | [LAB-09_PROJECT_ONBOARDING.md](LAB-09_PROJECT_ONBOARDING.md) | Baseline for approval – implementation pending | `onboarding-kit/` |
| LAB-09-POK | [LAB-09-POK_Project_Onboarding_Kit.md](LAB-09-POK_Project_Onboarding_Kit.md) | Draft (version 0.1) – pilot pending | `onboarding-kit/` |

## Supporting Records

| ID | File | Content |
|---|---|---|
| CA-2026-01 | [amendments/CA-2026-01_Consistency_Amendment.md](amendments/CA-2026-01_Consistency_Amendment.md) | Historical record of the pre-baseline consistency review and binding decisions D1–D5 |

## Rules for this folder

1. File names carry the document ID and a short title, never a version number. Change history is kept in Git.
2. Every change is made through a pull request approved by the Human Owner (governed path `docs/lab/**`).
3. From this initial baseline onward, a change that affects another LAB document is recorded in that document's revision record, or as a new amendment in `amendments/`.
4. Update the register above in the same pull request as the document change.
5. Where two documents conflict, the domain-authority rule in LAB-02 §1.3 applies.
