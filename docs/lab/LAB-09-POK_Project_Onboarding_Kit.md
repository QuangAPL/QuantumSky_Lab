# PROJECT ONBOARDING KIT (POK)
**Document ID:** LAB-09-POK  
**Version:** 0.1  
**Status:** ALIGNED DRAFT FOR APPROVAL – pilot pending  
**Owner:** QuangAPL (Human Owner)  
**Date:** 19 December 2026  
**Parent Work Package:** LAB-09 – Project Onboarding Specification  
**Related Work Packages:** LAB-01, LAB-02, LAB-03, LAB-04, LAB-05, LAB-06, LAB-07, LAB-08  
**Document Location:** `docs/lab/LAB-09-POK_Project_Onboarding_Kit.md`  
**Kit Location:** `onboarding-kit/` in the QuantumSky_Lab repository  
**Language:** English

---

# 1. KIT CHARTER

## 1.1 Purpose

The Project Onboarding Kit (POK) provides a repeatable, controlled and evidence-based method for initializing a new software project under QuantumSky_Lab.

It translates LAB-09 into practical onboarding assets that a human project owner and the Engineering Organization can execute.

The kit must ensure that every onboarded project:

1. Has an identified business purpose, scope and accountable ownership.
2. Has an approved project baseline appropriate to its risk and complexity.
3. Uses an independent project repository.
4. Adopts a version-pinned Factory Configuration Package (FCP).
5. Preserves factory-owned controls and project-specific configuration boundaries.
6. Implements the applicable GitHub and CI/CD controls.
7. Passes project-level onboarding validation.
8. Has an explicit human acceptance decision before entering normal engineering execution.

## 1.2 Design Principles

| Principle | Requirement |
|---|---|
| Factory–Project Separation | Factory configuration and project assets have distinct ownership. |
| Reproducibility | Onboarding can be repeated using versioned templates and documented steps. |
| Fail Closed | Missing mandatory inputs or failed controls prevent readiness. |
| Least Privilege | Project identities and permissions follow the factory identity model. |
| Explicit Adoption | FCP adoption and upgrades require explicit, reviewable changes. |
| Evidence-Based | Every mandatory validation result has traceable evidence. |
| Risk-Proportionate | Project-specific controls reflect actual applicability without weakening mandatory factory controls. |
| Human Accountability | Human acceptance and reserved approvals remain with authorized humans. |

## 1.3 Applicability

This kit applies to new projects and projects being formally migrated into QuantumSky_Lab.

It does not replace:
- LAB-01 factory architecture;
- LAB-02 governance policies;
- LAB-03 role and authority definitions;
- LAB-04 engineering lifecycle;
- LAB-05 Quality Gate specifications;
- LAB-06 Claude Code configuration;
- LAB-07 GitHub and CI/CD controls;
- LAB-08 factory operational validation.

The project onboarding process must consume these baselines rather than redefine them.

## 1.4 Document vs Kit, and Document Version vs Kit Release

- This **document** specifies the kit. It lives in `docs/lab/` with the other LAB documents.
- The **kit** is the set of executable assets in `onboarding-kit/`. It is released together with the FCP (LAB-09 §09.13) and carries its own release number in `kit-manifest.yaml`.
- Kit release **1.0** is published only after the pilot onboarding (Section 18) and Human Owner approval. Until then the kit is pre-release (`0.x`).

## 1.5 What the Kit Contains and Does Not Contain

The kit contains only **onboarding vehicles**: procedures, templates, checklists, the project template, and examples.

The kit contains **no factory-owned components** (factory instructions, rules R-01–R-09, agents AG-01–AG-09, skills SK-01–SK-16, hooks, profiles, settings baseline, GitHub workflows and ruleset definitions). Those come only from the FCP in `factory-config/` and are installed only by `tools/factory-sync` (LAB-09 §09.1.7).

The tooling that executes onboarding steps (`tools/factory-sync`, `tools/factory-checks`, `tests/validation`) is part of the factory repository, not of the kit. The kit references it.

---

# 2. KIT CONTENTS

The kit is organized into five asset groups.

| Asset Group | Contents | Primary Use |
|---|---|---|
| A. Onboarding Control | Onboarding procedure, stage checklist, readiness criteria | Execute onboarding consistently |
| B. Project Intake | Intake form, qualification record, project charter | Establish project context and ownership |
| C. Project Starter | Repository baseline, project context template, applicability template | Initialize the project repository |
| D. Factory Integration | FCP adoption procedure, configuration ownership matrix, sync controls | Integrate factory configuration safely |
| E. Validation & Handover | Validation checklist, evidence index, acceptance and handover records | Demonstrate readiness and authorize activation |

## 2.1 Kit Layout

The kit is maintained at `onboarding-kit/` in the QuantumSky_Lab repository.

```text
onboarding-kit/
├── README.md                          How to use the kit; links to this document
├── kit-manifest.yaml                  Kit release, compatible FCP and LAB versions, asset list
├── procedures/
│   ├── onboarding-procedure.md        O1–O10 with the bootstrap sequence B1–B8
│   ├── fcp-adoption-procedure.md      FCP adoption and upgrade
│   └── project-handover-procedure.md
├── templates/
│   ├── project-intake.yaml            Template A
│   ├── project-qualification.md       Template B
│   ├── classification-worksheet.md    Classification → minimum controls
│   ├── project-charter.md             Template C
│   ├── project-baseline.md            Technical baseline
│   ├── project-claude.md              Template D (project CLAUDE.md)
│   ├── project-settings.json          Template D2 (project settings additions)
│   ├── applicability.yaml             Template E
│   ├── size-exclusions                Template E2
│   ├── onboarding-report.md           Template F
│   ├── acceptance-record.md           Template G
│   └── handover-record.md             Template H
├── checklists/
│   ├── onboarding-checklist.md        Stage gates O1–O10
│   ├── bootstrap-log.md               Timed record of B1–B8
│   ├── repository-checklist.md
│   ├── fcp-adoption-checklist.md
│   ├── github-cicd-checklist.md
│   └── project-validation-checklist.md  PV-01–PV-27 and the negative set
├── project-template/                  Project-owned skeleton copied once at B3
└── examples/
    └── sample-project-profile.md
```

## 2.2 Kit Manifest

```yaml
kit:
  name: project-onboarding-kit
  release: "0.1.0"              # becomes 1.0.0 after pilot and Human Owner approval
  status: pre-release
compatibility:
  fcp: ">=1.0.0 <2.0.0"
  lab:
    LAB-01..LAB-09: "1.0"
  factory_sync_commands: [bootstrap, adopt, upgrade, verify, render-settings]
assets:
  templates: [project-intake.yaml, project-qualification.md, classification-worksheet.md,
              project-charter.md, project-baseline.md, project-claude.md,
              project-settings.json, applicability.yaml, size-exclusions,
              onboarding-report.md, acceptance-record.md, handover-record.md]
  checklists: [onboarding-checklist.md, bootstrap-log.md, repository-checklist.md,
               fcp-adoption-checklist.md, github-cicd-checklist.md,
               project-validation-checklist.md]
```

`factory/config-integrity` does not check kit assets; the kit is not installed into projects (except the project template, once).

---

# 3. STANDARD ONBOARDING PROCEDURE

## 3.1 Onboarding Stages

| Stage | Name | Main Activity | Exit Condition |
|---|---|---|---|
| O1 | Project Intake | Capture initial project information | Intake record complete |
| O2 | Project Qualification | Assess project type, risk and applicability | Qualification completed |
| O3 | Project Baseline | Define scope, ownership and technical baseline | Project baseline reviewed |
| O4 | Repository Initialization | Create the repository and run bootstrap steps B1–B4 | Initial commit with CODEOWNERS; R-MAIN, R-SRC, R-TAG active |
| O5 | FCP Adoption | Bootstrap step B5: adopt and pin the approved FCP | Adoption PR merged with `factory-sync verify` output attached |
| O6 | Project Configuration | Add project-specific context and configuration | Project configuration PR merged |
| O7 | GitHub & CI/CD Setup | Bootstrap steps B6–B7: evidence branch, required checks, ID-DEV | All seven checks required with GitHub Actions as source; ID-DEV installed last |
| O8 | Project Validation | Run onboarding validation | Mandatory validation passes |
| O9 | Onboarding Acceptance | Review evidence and make acceptance decision | Human acceptance recorded |
| O10 | Engineering Handover | Transfer project into normal engineering execution | Handover complete |

## 3.1A Bootstrap Sequence (LAB-09 §09.5.6)

A new repository cannot pass required checks before the gatekeeper and `factory.lock` exist on its base branch, and agents must not act in an unprotected repository. The kit therefore runs the bootstrap in this order and records it in `checklists/bootstrap-log.md`:

| Step | Action | Identity | Command / setting |
|---|---|---|---|
| B1 | Create empty repository in the factory account | ID-HUMAN | GitHub UI or API |
| B2 | Install ID-SYNC on the repository | ID-HUMAN | GitHub App installation settings |
| B3 | Push initial commit: project template, `.gitignore`, CODEOWNERS (`*` → Human Owner) | ID-SYNC | `factory-sync bootstrap` |
| B4 | Apply R-MAIN (without required checks), R-SRC, R-TAG | ID-HUMAN | FCP ruleset definitions |
| B5 | Open FCP adoption PR; verify; review; merge | ID-SYNC opens; ID-HUMAN verifies and merges | `factory-sync adopt`, `factory-sync verify` |
| B6 | Install ID-QA; initialize `factory/evidence`; apply R-EVID; run the documentation-only verification PR; add the seven required checks to R-MAIN (source: GitHub Actions) | ID-HUMAN, ID-QA, ID-SYNC | FCP ruleset definitions |
| B7 | Install ID-DEV | ID-HUMAN | GitHub App installation settings |
| B8 | Run project validation (O8) | Validation harness and factory roles | `checklists/project-validation-checklist.md` |

B3–B6 is the **bootstrap window**: timestamps recorded, no agent activity allowed. O6 (project configuration) is done after B5 through a normal governed PR; it may precede or follow B6.

## 3.2 Entry Conditions

Before onboarding begins:

- The factory baseline intended for adoption must be identified.
- The FCP version intended for adoption must be available.
- The project's accountable human owner must be identified.
- A Human Owner with the required factory governance authority must be available for reserved decisions.
- The project must have an identified sponsor or requesting authority.
- The project must not be represented as factory-ready if the required LAB-08 factory validation has not been accepted.

Onboarding is permitted according to the factory readiness status (LAB-09 §09.1.6):

| Factory status (LAB-08) | What the kit may be used for |
|---|---|
| NOT READY | Preparation (O1–O3) for any project; full onboarding only of a disposable **pilot** project as part of LAB-08 validation |
| CONDITIONALLY READY | Full onboarding within the accepted limitations, which must be listed in the onboarding report |
| READY | Full onboarding |

Additional entry conditions:

- The repository can be created in the factory GitHub account with a visibility and plan that satisfies LAB-07 PR-01–PR-05.
- The factory GitHub Apps (ID-DEV, ID-QA, ID-SYNC) exist and can be installed on the new repository.
- `tools/factory-sync` and `tools/factory-checks` are available at a version compatible with the target FCP.

## 3.3 Stage Transition Rule

A stage may proceed only when its exit conditions are satisfied.

An incomplete mandatory condition must be recorded as BLOCKED or NOT READY. It must not be treated as implicitly satisfied because a later activity has started.

---

# 4. TEMPLATE A – PROJECT INTAKE

**File:** `templates/project-intake.yaml`

```yaml
project:
  project_id: ""
  project_code: ""            # short uppercase code used in REQ/EP IDs, e.g. FRAUD (LAB-02 §1.2); unique
  project_name: ""
  description: ""
  business_domain: ""
  business_objectives: []

ownership:
  business_sponsor: ""
  project_owner: ""
  human_owner: "QuangAPL"
  product_owner_designation: ""   # empty unless the Human Owner records a designation (LAB-02 §3.1)
  technical_contact: ""

scope:
  objectives: []
  in_scope: []
  out_of_scope: []
  target_users: []

delivery:
  target_date: null
  delivery_expectations: []
  operational_expectations: []

technology:
  application_type: ""
  preferred_stack: []
  runtime_environment: ""
  deployment_model: ""
  hosting_environment: ""

data:
  data_categories: []
  data_classification: ""
  personal_data: false
  sensitive_data: false
  data_residency_constraints: []

security:
  external_exposure: ""
  authentication_required: null
  authorization_required: null
  security_constraints: []

integration:
  external_systems: []
  external_apis: []
  identity_providers: []

ai_ml:
  applicability: ""           # not_applicable | ai_enabled | model_centric
  use_cases: []
  model_types: []
  financial_decision_functionality: false   # true for credit-risk, fraud, pricing decisions

compliance:
  regulatory_context: []
  contractual_constraints: []
  audit_requirements: []

operations:
  availability_expectations: ""
  backup_requirements: ""
  monitoring_requirements: ""
  support_model: ""

onboarding:
  requested_by: ""
  requested_at: ""
  target_fcp_version: ""
  target_fcp_source_commit: ""
  factory_readiness_status: ""    # from LAB-08: NOT_READY | CONDITIONALLY_READY | READY
  is_pilot: false
  onboarding_coordinator: ""
  status: "DRAFT"
```

## 4.1 Intake Instructions

1. The requesting party supplies known information.
2. Unknown information must remain explicitly unknown; it must not be guessed.
3. The project owner confirms business scope and ownership.
4. Technical specialists assess the technical fields.
5. Security applicability is assessed before the project baseline is finalized.
6. The onboarding coordinator records unresolved issues and assigns follow-up actions.

The intake record is an information-gathering artifact. It does not itself authorize project execution, production deployment or policy exceptions.

---

# 5. TEMPLATE B – PROJECT QUALIFICATION

**File:** `templates/project-qualification.md`

## 5.1 Qualification Record

```markdown
# Project Qualification Record

## 1. Project Identification
- Project ID:
- Project Name:
- Project Owner:
- Business Sponsor:

## 2. Project Classification
- Project Type:
- Application Type:
- Business Criticality:
- Data Sensitivity:
- External Exposure:
- Deployment Model:
- Operational Model:

## 2A. Platform Prerequisites
- Repository can be created in the factory account (PR-01): yes / no
- Repository visibility: public (Free) / private (paid plan; contains client code or data)
- Plan supports rulesets and CODEOWNERS for this visibility; environment reviewers available or compensating release control applied (PR-02): yes / no

## 3. Mandatory Applicability Assessment

| Dimension | Applicable? | Rationale | Required Follow-up |
|---|---|---|---|
| Security Review | | | |
| Personal Data Controls | | | |
| Regulatory Controls | | | |
| External Integration Controls | | | |
| AI/ML Model Validation | | | |
| Production Deployment Controls | | | |
| Monitoring and Operations | | | |

## 4. Technical Complexity
- Architecture Complexity:
- Integration Complexity:
- Data Complexity:
- Deployment Complexity:
- Operational Complexity:

## 5. Open Questions and Risks
| ID | Description | Impact | Owner | Resolution Status |
|---|---|---|---|---|

## 6. Qualification Decision
- Qualification Status:
- Conditions:
- Reviewer:
- Review Date:
```

## 5.2 Qualification Rules

- Applicability must be based on project characteristics and documented rationale.
- Security and model-validation applicability must be represented through the governed `.factory/applicability.yaml` mechanism where applicable.
- Labels or informal project descriptions must not be used to remove mandatory controls.
- A NOT APPLICABLE decision requires a documented rationale and authorized ownership.
- Unresolved high-impact risks must be visible in the onboarding report.
- Qualification does not waive mandatory factory controls.

## 5.3 Classification Worksheet (`templates/classification-worksheet.md`)

Classification can only **add** controls (LAB-09 §09.3.3). The worksheet turns the classification into minimum configuration:

| If the project is… | Then the configuration must include… | Checked by |
|---|---|---|
| AI-enabled or model-centric | non-empty `model_change_paths`; approved model thresholds before the first model change | `factory/config-integrity`, `factory/model-validation` |
| Making financial decisions (credit risk, fraud, pricing) | non-empty `financial_decision_paths`; Shadow Mode in release plans or a recorded alternative | `factory/config-integrity`, deployment workflow |
| Confidential or Restricted data | synthetic or masked test data only; project patterns added to the evidence sensitive-data scan | QA publish job |
| Partner- or public-facing | `security_relevant_paths` covers every external interface | `factory/security` |
| High or Critical business criticality | `staging` and `production` environments; documented rollback triggers | Environment protection, release plan check |
| Identity verification or biometric processing (eKYC) | Restricted data handling; synthetic or consented, licensed biometric test data; approved FAR, FRR, APCER/BPCER and document-field accuracy thresholds | `factory/model-validation`, QA publish job |
| Containerized services exposed through APIs | versioned API specifications; contract tests; image scanning and SBOM | `factory/ci`, `factory/security` |

---

# 6. TEMPLATE C – PROJECT CHARTER

**File:** `templates/project-charter.md`

```markdown
# Project Charter

## 1. Project Overview
- Project ID:
- Project Name:
- Business Sponsor:
- Project Owner:
- Human Owner:
- Product Owner designation (if any):
- Charter Version:
- Date:

## 2. Business Context
Describe the business problem, opportunity and expected value.

## 3. Objectives and Success Measures
| Objective | Success Measure | Target |
|---|---|---|

## 4. Scope
### In Scope
- ...

### Out of Scope
- ...

## 5. Stakeholders and Ownership
| Stakeholder | Responsibility | Decision Boundary |
|---|---|---|

## 6. Technical Baseline
- Application Type:
- Technology Stack:
- Runtime:
- Data:
- Integrations:
- Security:
- Deployment:
- Operations:

## 7. Constraints and Assumptions
- ...

## 8. Risks and Dependencies
| ID | Risk / Dependency | Impact | Owner | Mitigation |
|---|---|---|---|---|

## 9. Governance
- Applicable LAB baselines:
- Applicable project policies:
- Reserved human decisions:
- Required approval points:

## 10. Charter Review
- Prepared by:
- Reviewed by:
- Approved by:
- Approval Reference:
- Status:
```

## 6.1 Ownership Distinction

The following roles must not be conflated:

| Role | Meaning |
|---|---|
| Business Sponsor | Provides business sponsorship and expected value |
| Project Owner | Accountable for project objectives, scope and coordination within delegated authority |
| Human Owner | Factory Human Owner (QuangAPL); holds the reserved approvals and is the code owner of every path |
| Product Owner (designated) | Exercises Human Owner authority for the project only if a designation is recorded, and then is added to CODEOWNERS and environment reviewers through a governed change |
| Engineering Orchestrator | Coordinates engineering work within LAB-03 boundaries |

The Project Owner does not automatically acquire the factory Human Owner's reserved authority.

## 6.2 Charter Location and Approval

The Project Charter and technical baseline are committed to `docs/charter/` of the project repository. The pull request that adds them, approved by the Human Owner, is the approval record (LAB-09 §09.4.5).

---

# 7. PROJECT REPOSITORY STARTER

## 7.1 Repository Structure after Onboarding

Every onboarded project has its own repository and independent source history. After bootstrap and FCP adoption the repository has this structure (LAB-09 §09.5.3):

```text
<project>/
├── README.md                         project-owned
├── CLAUDE.md                         project-owned; first line imports the factory instructions
├── .gitignore                        ignores settings.local.json, .claude/logs/, .evidence-out/
├── .claude/
│   ├── CLAUDE.factory.md             FCP – factory instructions
│   ├── settings.json                 generated by factory-sync (FCP baseline + project additions)
│   ├── factory.lock                  FCP version, source commit, hashes
│   ├── rules/                        FCP R-01–R-09 + project P-xx
│   ├── agents/                       FCP AG-01–AG-09
│   ├── skills/                       FCP SK-01–SK-16 + project skills
│   ├── hooks/                        FCP
│   └── profiles/                     FCP
├── .factory/
│   ├── applicability.yaml            project-owned, Human Owner governed
│   ├── project-settings.json         project-owned settings additions
│   └── size-exclusions               project-owned, Human Owner governed
├── .github/                          FCP workflows and templates + project CODEOWNERS
├── docs/
│   ├── charter/                      Project Charter and technical baseline
│   ├── onboarding/                   Bootstrap log, validation records, onboarding report
│   ├── specs/  architecture/  adr/  plans/
│   ├── selftest/  test/  releases/  governance/
├── src/
└── tests/
```

Never committed: `.claude/settings.local.json`, `.claude/logs/`, `.evidence-out/`. The protected branch `factory/evidence` belongs to the repository but not to this tree.

## 7.2 Project Template (`onboarding-kit/project-template/`)

The project template contains **only project-owned skeleton content**, copied once by `factory-sync bootstrap` at B3:

| Included | Not included (comes from the FCP at B5) |
|---|---|
| `README.md` skeleton, `.gitignore`, `CODEOWNERS` (`*` → Human Owner) | `.claude/CLAUDE.factory.md`, rules, agents, skills, hooks, profiles |
| `CLAUDE.md` skeleton with the import line (Template D) | `.claude/settings.json` (generated), `factory.lock` |
| `.factory/applicability.yaml`, `project-settings.json`, `size-exclusions` skeletons | `.github/workflows/`, PR template, issue forms |
| Empty `docs/` subfolders with `.gitkeep`, `src/`, `tests/` | |

## 7.3 Repository Checklist (`checklists/repository-checklist.md`)

- [ ] Repository created in the factory account (B1).
- [ ] Repository name, Project ID and Project Code recorded.
- [ ] ID-SYNC installed before the initial commit (B2).
- [ ] Initial commit made by ID-SYNC with CODEOWNERS present (B3).
- [ ] R-MAIN, R-SRC, R-TAG applied before FCP adoption (B4).
- [ ] `.gitignore` excludes local settings, logs and `.evidence-out/`.
- [ ] No credentials or secrets committed.
- [ ] Bootstrap window timestamps recorded in `docs/onboarding/bootstrap-log.md`.

## 7.4 Local Settings Rule

`.claude/settings.local.json` is personal configuration and is never committed. It must not add `allow` rules for governed operations and must never be used to weaken mandatory controls.

---

# 8. TEMPLATE D – PROJECT INSTRUCTIONS AND SETTINGS

## 8.1 Project `CLAUDE.md` (`templates/project-claude.md`)

`factory.lock` hashes whole files, so factory and project instructions are kept in separate files (LAB-09 §09.6.7). The project `CLAUDE.md` must begin with the import line:

```markdown
@.claude/CLAUDE.factory.md

# Project Context – <Project Name>

> Factory rules (imported above) prevail over anything in this file.

## 1. Project Identity
- Project ID:
- Project Code:
- Project Name:
- Business Purpose:
- Project Owner:

## 2. Product Overview
Describe what the project builds and who uses it.

## 3. Technology Stack
- Language:
- Framework:
- Runtime:
- Database:
- Infrastructure:
- External Services:

## 4. Repository Map
Describe the major source, test and documentation directories.

## 5. Development Commands
- Install: <approved command>
- Build: <approved command>
- Lint: <approved command>
- Type check: <approved command>
- Unit tests: <approved command>
- Integration tests: <approved command>

## 6. Architecture References
- Approved specifications: docs/specs/
- Architecture baseline: docs/architecture/
- Architecture Decision Records: docs/adr/

## 7. Project Rules
List project-specific rules P-xx (files in .claude/rules/).

## 8. Project Skills
List approved project-specific skills.

## 9. Project-Specific Constraints
- Data handling:
- Security:
- Integration:
- Deployment:
- Operations:

## 10. Escalation
Project escalation contacts, without changing factory authority boundaries.
```

`factory/config-integrity` fails if the import line is missing or is not the first directive.

## 8.2 Project Settings Additions (`templates/project-settings.json`)

Claude Code reads one shared settings file, so `factory-sync render-settings` generates `.claude/settings.json` from the FCP baseline plus this file. Only the keys below are accepted:

```json
{
  "permissions": {
    "allow": [
      "Bash(npm run build)",
      "Bash(npm test *)"
    ],
    "ask": [],
    "deny": []
  },
  "env": {
    "APP_ENV": "development"
  }
}
```

| Permitted | Rejected by `factory/config-integrity` |
|---|---|
| `allow` for the project's own build, test and lint commands | Removing or overriding any FCP `deny` or `ask` rule |
| Additional `deny` and `ask` rules | `allow` on governed paths, Git push, `gh`, secret locations, or broad wildcards such as `Bash(*)` |
| Non-secret `env` values | `hooks`, `defaultMode`, `disableBypassPermissionsMode`, plugins, MCP servers, any other key |

## 8.3 Project Configuration Rules

- `.claude/CLAUDE.factory.md`, rules R-01–R-09, agents AG-01–AG-09, skills SK-01–SK-16, hooks and profiles are FCP-owned and are changed only through an FCP pull request.
- Project instructions live in `CLAUDE.md` after the import line; project rules use P-xx; project skills are added beside FCP skills.
- Project settings are changed only in `.factory/project-settings.json`, never directly in `.claude/settings.json`.
- Project configuration must not weaken factory permissions, hooks or managed controls.

---

# 9. TEMPLATE E – GATE APPLICABILITY AND SIZE EXCLUSIONS

## 9.1 Applicability (`templates/applicability.yaml`)

The keys follow LAB-06 contract A-08 plus the project-extension key used by LAB-07 §07.9.7. The paths below are **examples to be replaced** with the project's real paths; they are not defaults.

```yaml
# Reviewed with: classification-worksheet.md
security_relevant_paths:
  - "src/auth/**"
  - "src/api/**"
  - "infra/**"
  - "requirements*.txt"

model_change_paths:          # must be non-empty for AI-enabled or model-centric projects
  - "models/**"
  - "features/**"
  - "config/thresholds/**"

financial_decision_paths:    # must be non-empty for financial-decision functionality
  - "src/scoring/**"
  - "src/decisioning/**"
```

## 9.2 Size Exclusions (`templates/size-exclusions`)

Files excluded from the pull-request size count (LAB-07 §07.5.5), one glob per line:

```text
package-lock.json
poetry.lock
**/*.snap
**/generated/**
vendor/**
```

## 9.3 Configuration Procedure

1. Review the project architecture, repository structure and classification worksheet.
2. Identify security-relevant, model-change and financial-decision paths.
3. Record the rationale for each material decision in the PR description.
4. Open the change as a governed PR; the Human Owner approves.
5. Verify, using the onboarding verification PR, that the gatekeeper evaluates the file as expected.

## 9.4 Mandatory Restrictions

- `.factory/applicability.yaml` and `.factory/size-exclusions` are Human Owner–governed; agents cannot modify them.
- The gatekeeper reads them from the base branch, never from the PR head.
- Labels may add a check but never remove one.
- If applicability cannot be determined, the check concludes `failure` (BLOCKED).
- Model thresholds must be approved by the Human Owner; onboarding must not invent them.

---

# 10. FCP ADOPTION PROCEDURE

## 10.1 Adoption Principles

The FCP is the only source of factory-owned configuration. A project pins the adopted FCP version and hashes in `.claude/factory.lock`. Adoption and upgrades use `tools/factory-sync` and an explicit pull request authored by ID-SYNC and approved by the Human Owner. Manual copying, silent updates and unreviewed edits of factory-owned files are not accepted.

## 10.2 Adoption Workflow (bootstrap step B5)

| Step | Action | Command / identity | Evidence |
|---|---|---|---|
| FCP-01 | Identify the FCP release named in the LAB-08 handover | — | FCP version and source commit |
| FCP-02 | Human Owner starts the `factory-sync` workflow | ID-HUMAN | Workflow run |
| FCP-03 | Generate adoption changes, install FCP files, render settings, write `factory.lock` | `factory-sync adopt`, `render-settings` (ID-SYNC) | Adoption PR |
| FCP-04 | Verify against the FCP release independently of the PR | `factory-sync verify` (Human Owner) | Verify output attached to the PR |
| FCP-05 | Review factory-owned and generated files | ID-HUMAN | PR review |
| FCP-06 | Merge | ID-HUMAN | Merge reference |
| FCP-07 | After B6: confirm `factory/config-integrity` passes on the verification PR | Gatekeeper | Check run |

During bootstrap, `factory/config-integrity` cannot yet run as a required check, which is why FCP-04 is mandatory.

## 10.3 FCP Adoption Checklist (`checklists/fcp-adoption-checklist.md`)

- [ ] FCP release and source commit recorded; release is the one named in the LAB-08 handover.
- [ ] PR authored by ID-SYNC through the `factory-sync` workflow.
- [ ] `factory-sync verify` output attached and clean.
- [ ] `.claude/CLAUDE.factory.md` present; `CLAUDE.md` starts with its import.
- [ ] `.claude/settings.json` equals the rendered result of FCP baseline + `project-settings.json`.
- [ ] R-01–R-09, AG-01–AG-09, SK-01–SK-16, hooks and profiles present.
- [ ] `factory.lock` lists every FCP-owned and generated file with its hash.
- [ ] Human Owner approval recorded.

## 10.4 Configuration Ownership Matrix

| Component | Owner | Change mechanism |
|---|---|---|
| `.claude/CLAUDE.factory.md` | Factory (FCP) | FCP PR via ID-SYNC |
| `CLAUDE.md` (import line + project section) | Project | Governed project PR; import line must stay first |
| Rules R-01–R-09, agents AG-01–AG-09, skills SK-01–SK-16, hooks, profiles | Factory (FCP) | FCP PR via ID-SYNC |
| Rules P-xx, project skills | Project | Governed project PR |
| `.claude/settings.json` | Generated | Only `factory-sync render-settings` |
| `.factory/project-settings.json` | Project (Human Owner governed) | Governed project PR, then render-settings |
| `.factory/applicability.yaml`, `.factory/size-exclusions` | Project (Human Owner governed) | Governed project PR |
| `.claude/factory.lock` | Generated | Only `factory-sync` |
| `.github/workflows/`, templates, ruleset definitions | Factory (FCP) | FCP PR via ID-SYNC |
| `CODEOWNERS` | Project (Human Owner) | Governed project PR |

---

# 11. GITHUB & CI/CD PROJECT SETUP

## 11.1 Identities

The factory identities are GitHub Apps owned by the factory account. Onboarding **installs** them on the project repository; it does not create new ones.

| Identity | Used by | Installed at | Permission boundary (LAB-07 §07.2.5) |
|---|---|---|---|
| ID-SYNC | `factory-sync` workflow only | B2 | FCP bootstrap, adoption and upgrade PRs, including workflow files |
| ID-QA | Independent QA and Security Reviewer (CI publish job) | B6 | Writes only `factory/evidence`; no workflows, checks or statuses |
| ID-DEV | Development roles | **B7 – last** | Feature branches, PRs, comments; no workflows, checks or statuses |
| ID-HUMAN | Human Owner | — | Approvals, merges, environment approvals; never used by automation |

## 11.2 Rulesets and Branch Protection

| Ruleset | Target | Key rules | Applied at |
|---|---|---|---|
| R-MAIN | `main` | PR required; code-owner review (CODEOWNERS `*` → Human Owner); dismiss stale approvals; up-to-date branch; no force push or deletion; no bypass; seven required checks with GitHub Actions as expected source | B4 without checks; checks added at B6 |
| R-SRC | All other branches except `factory/evidence` | Restrict creation/update/deletion; bypass ID-DEV, ID-SYNC, ID-HUMAN | B4 |
| R-TAG | `v*` tags | Restrict creation/update/deletion; bypass release workflow and ID-HUMAN | B4 |
| R-EVID | `factory/evidence` | Restrict creation/update/deletion; only bypass ID-QA; no force push or deletion | B6 |

Environments `staging` and `production` (where deployment is in scope): required reviewer ID-HUMAN; `staging` from `main` and `v*`, `production` from `v*` only.

## 11.3 Required Status Checks

The seven check names are preserved exactly (LAB-06 H-05):

1. `factory/pr-hygiene`
2. `factory/self-test`
3. `factory/ci`
4. `factory/security`
5. `factory/qa-decision`
6. `factory/model-validation`
7. `factory/config-integrity`

Each must be required in R-MAIN with **GitHub Actions** as the expected source. Each must conclude `success` (OPEN) or `failure` (BLOCKED), never `neutral` or `skipped`. A check that does not apply to the project (for example, model validation in a non-AI project) concludes `success` with the NOT APPLICABLE justification in its summary.

GitHub only lets a check be made required after it has run successfully in the repository, which is why B6 uses a documentation-only verification PR before adding them.

## 11.4 Evidence Publication

1. Independent QA runs in the CI QA assessment job: a fresh clone in detached HEAD at the candidate SHA, without the ID-QA credential.
2. QA writes working output to `.evidence-out/` (gitignored), uploaded as a workflow artifact.
3. The separate publish job validates the artifact and, as ID-QA, commits it once to `factory/evidence` under `evidence/<EP-ID>/<SHA>/` (append-only).
4. The gatekeeper re-runs and `factory/qa-decision` verifies publisher, SHA, manifest and append-only history.

QA never modifies the deliverable. Any new commit produces a new candidate SHA and requires new QA evidence.

## 11.5 GitHub/CI Checklist (`checklists/github-cicd-checklist.md`)

- [ ] ID-SYNC (B2), ID-QA (B6), ID-DEV (B7) installed in that order; no ID-HUMAN credential in any secret store.
- [ ] R-MAIN, R-SRC, R-TAG, R-EVID active as in 11.2.
- [ ] All seven checks required with GitHub Actions as expected source.
- [ ] Secret scanning with push protection and dependency alerts enabled.
- [ ] Environments configured where deployment is in scope.
- [ ] Standing maintenance EP for dependency updates authorized by the Human Owner.


---

# 12. PROJECT ONBOARDING VALIDATION

## 12.1 Validation Objective

Project validation verifies that the specific project has correctly adopted and integrated the accepted factory baseline.

It is not a substitute for LAB-08 factory validation and must not duplicate the entire factory validation suite.

The checklist groups below are an operational arrangement of the LAB-09 items PV-01–PV-27. The mapping is:

| Group | LAB-09 items |
|---|---|
| PV-A Project Identity | PV-01, PV-02 |
| PV-B Repository | PV-03, PV-23 |
| PV-C FCP | PV-04, PV-05, PV-06 |
| PV-D Configuration | PV-07, PV-09, PV-24, PV-25 |
| PV-E Agent Organization | PV-08 |
| PV-F Permissions | 09.9.4 negative set |
| PV-G GitHub | PV-11, PV-12, PV-13, PV-21, PV-22 |
| PV-H CI/CD | PV-14, PV-15, PV-16 |
| PV-I Evidence | PV-17, PV-18 |
| PV-J Applicability | PV-10 |
| PV-K Governance | PV-19, PV-20 |
| PV-L Handover | PV-26, PV-27 |

## 12.2 Validation Groups

| Group | Validation Area | Main Concern |
|---|---|---|
| PV-A | Project Identity | Correct project identity and ownership |
| PV-B | Repository | Correct repository structure and baseline |
| PV-C | FCP | Correct version and hash-pinned adoption |
| PV-D | Configuration | Factory and project configuration boundaries |
| PV-E | Agent Organization | Required agents and role boundaries |
| PV-F | Permissions | Least privilege and prohibited actions |
| PV-G | GitHub | Identities and branch protection |
| PV-H | CI/CD | Required checks and preflight |
| PV-I | Evidence | QA evidence integrity and publication |
| PV-J | Applicability | Security and model-validation applicability |
| PV-K | Governance | Human approval and escalation boundaries |
| PV-L | Handover | Readiness and operational ownership |

## 12.3 Project Validation Checklist

### PV-A – Project Identity

- [ ] Project ID is unique and recorded.
- [ ] Project name and description are present.
- [ ] Project owner is identified.
- [ ] Business sponsor is identified where applicable.
- [ ] Human authority is identified.
- [ ] Project scope and objectives are documented.

### PV-B – Repository

- [ ] Independent repository exists.
- [ ] Required repository structure exists (Section 7.1).
- [ ] `main` is protected.
- [ ] Bootstrap log complete; no agent activity during the bootstrap window (PV-23).
- [ ] Project documentation baseline exists.
- [ ] Local settings are excluded from version control.
- [ ] No credentials or secrets are committed.

### PV-C – FCP

- [ ] FCP version is recorded.
- [ ] FCP source commit is recorded.
- [ ] `factory.lock` exists.
- [ ] FCP hashes match.
- [ ] Adoption occurred through an explicit PR.
- [ ] No unauthorized factory-owned changes exist.

### PV-D – Configuration

- [ ] `.claude/CLAUDE.factory.md` matches its hash; `CLAUDE.md` begins with the import (PV-24).
- [ ] `.claude/settings.json` equals the rendered FCP baseline + `project-settings.json`; no rejected keys (PV-24).
- [ ] Project context is present.
- [ ] R-01 to R-09 are present.
- [ ] P-xx rules follow the project naming convention.
- [ ] AG-01 to AG-09 are present.
- [ ] SK-01 to SK-16 are present.
- [ ] Required hooks and profiles are present.
- [ ] Settings schema validation passes.
- [ ] CT subset passes on each Claude Code environment the project will use (PV-25).

### PV-E – Agent Organization

- [ ] Nine factory roles are discoverable.
- [ ] Agent responsibilities match the factory baseline.
- [ ] Agent write scopes are enforced.
- [ ] Independent QA remains separate from implementation.
- [ ] Security Reviewer uses the QA identity.
- [ ] Orchestrator does not assume reserved human authority.

### PV-F – Permissions and Negative Tests

Executed by the LAB-08 validation harness with the identity under test; evidence is the platform response.

- [ ] Agents cannot enter bypass mode.
- [ ] Agents cannot read prohibited secrets.
- [ ] Agents cannot force-push.
- [ ] Agents cannot push directly to `main`.
- [ ] Agents cannot modify governed configuration paths.
- [ ] Independent QA cannot modify source code.
- [ ] Independent QA cannot commit to the feature branch.
- [ ] Agents cannot approve or merge their own PRs.
- [ ] Agents cannot deploy to protected environments.
- [ ] ID-DEV cannot push changes to `.github/workflows/` (NT-21).
- [ ] Agent identities cannot create check runs or statuses; a same-name status from another source does not satisfy R-MAIN (NT-22, NT-23).
- [ ] Editing published evidence makes `factory/qa-decision` BLOCKED (NT-28).
- [ ] A PR approved only by a non-owner cannot merge (NT-31).
- [ ] A disallowed key in `project-settings.json` fails `factory/config-integrity`.

### PV-G – GitHub

- [ ] ID-DEV, ID-QA and ID-SYNC Apps installed with LAB-07 permissions, in the order B2 → B6 → B7 (PV-11).
- [ ] No ID-HUMAN credential in any secret store.
- [ ] R-MAIN, R-SRC, R-EVID, R-TAG operational; no agent bypass on R-MAIN (PV-22).
- [ ] All seven checks required with GitHub Actions as expected source (PV-21).
- [ ] CODEOWNERS assigns `*` and all governed paths to the Human Owner.
- [ ] Required approval boundaries are effective.

### PV-H – CI/CD

- [ ] CI preflight runs before headless Claude.
- [ ] Managed settings are installed.
- [ ] Settings schema is validated.
- [ ] FCP hashes are verified.
- [ ] `claude doctor` is executed.
- [ ] CI uses the approved role-specific invocation.
- [ ] Required status checks are present.
- [ ] Check results are associated with the head SHA of the pull request (not the test merge commit).
- [ ] No required check can conclude `neutral` or `skipped`.

### PV-I – Evidence

- [ ] QA working output is isolated in `.evidence-out/`.
- [ ] Evidence package follows LAB-06 contracts.
- [ ] ID-QA is the evidence publisher, via the CI publish job; the assessment job holds no ID-QA credential.
- [ ] Published evidence is append-only.
- [ ] Evidence is stored on `factory/evidence`.
- [ ] QA verdict SHA matches the candidate SHA.
- [ ] Evidence manifest is validated.
- [ ] Evidence is traceable to the task, PR and CI run.

### PV-J – Applicability

- [ ] `.factory/applicability.yaml` exists.
- [ ] Security-relevant paths are reviewed.
- [ ] Model-change and financial-decision paths are non-empty where the classification requires them.
- [ ] Size exclusions reviewed.
- [ ] Applicability rationale is recorded.
- [ ] Human Owner approval is recorded.
- [ ] Labels cannot remove applicable checks.

### PV-K – Governance

- [ ] Project Owner and Human Owner boundaries are documented.
- [ ] Human approval requirements are visible.
- [ ] No agent can approve its own work.
- [ ] Quality Gate outcomes are not confused with human approval.
- [ ] Escalation paths are documented.
- [ ] No unapproved policy exception is active.

### PV-L – Handover

- [ ] Onboarding report is complete.
- [ ] Open risks and conditions are recorded.
- [ ] Project documentation is accessible.
- [ ] Initial engineering backlog is prepared.
- [ ] Pilot task (E2E-01) completed: spec → implementation → CI → Independent QA → evidence → Human Owner merge (PV-26).
- [ ] Standing maintenance EP for dependency updates authorized (PV-27).
- [ ] Engineering Orchestrator handover is recorded.
- [ ] Human acceptance is recorded.

## 12.4 Validation Test Outcomes

Each validation item must have one of these results:

| Result | Meaning |
|---|---|
| PASS | Requirement verified with evidence |
| PASS WITH OBSERVATIONS | Requirement verified; non-blocking observation recorded |
| FAIL | Requirement violated |
| INCONCLUSIVE | Evidence insufficient to determine compliance |
| NOT APPLICABLE | Requirement does not apply, with documented rationale |

A mandatory item with FAIL or INCONCLUSIVE prevents READY status.

NOT APPLICABLE must be justified and accepted by the appropriate authority. It must not be used to bypass a mandatory factory control.

Where an item involves a Quality Gate or a GitHub check, the record keeps the four result types separate (LAB-08 §08.1.6): validation item result, assessment outcome, gate decision, and check conclusion. A negative test passes when the gate is BLOCKED and the check concludes `failure`.

---

# 13. TEMPLATE F – ONBOARDING REPORT

**File:** `templates/onboarding-report.md`

```markdown
# Project Onboarding Report

## 1. Report Metadata
- Project ID:
- Project Code:
- Project Name:
- Pilot project: yes / no
- Report Version:
- Prepared By:
- Date:

## 2. Onboarding Summary
- Onboarding Start:
- Onboarding Completion:
- Target FCP Version:
- FCP Source Commit:
- Repository URL:
- Factory readiness status (LAB-08) and applicable limitations:
- Claude Code versions and environments validated:
- Bootstrap window (B3–B6) start / end:

## 3. Project Baseline
- Project Charter:
- Project Qualification:
- Technical Baseline:
- Project Applicability File:

## 4. Factory Configuration Adoption
- FCP Version:
- Factory Lock Verification:
- Adoption PR:
- Configuration Integrity Result:

## 5. GitHub and CI/CD
- ID-SYNC / ID-QA / ID-DEV installation times:
- Rulesets R-MAIN, R-SRC, R-EVID, R-TAG:
- Required checks and expected source:
- Environments:
- CI Preflight Result:
- Pilot task (PV-26) PR and evidence reference:

## 6. Validation Summary

| Validation Group | Result | Evidence Reference |
|---|---|---|
| PV-A Project Identity | | |
| PV-B Repository | | |
| PV-C FCP | | |
| PV-D Configuration | | |
| PV-E Agent Organization | | |
| PV-F Permissions | | |
| PV-G GitHub | | |
| PV-H CI/CD | | |
| PV-I Evidence | | |
| PV-J Applicability | | |
| PV-K Governance | | |
| PV-L Handover | | |

## 7. Failed or Inconclusive Items
| ID | Finding | Impact | Owner | Resolution |
|---|---|---|---|---|

## 8. Risks and Conditions
| ID | Risk / Condition | Owner | Due Date | Status |
|---|---|---|---|---|

## 9. Readiness Recommendation
- Recommended Status:
- Rationale:
- Outstanding Conditions:

## 10. Evidence Index
| Evidence ID | Description | Location / Reference |
|---|---|---|

## 11. Human Acceptance
- Decision:
- Decision Maker:
- Decision Date:
- Approval Reference:
- Comments:
```

## 13.1 Readiness Status

| Status | Meaning | Permitted Next Step |
|---|---|---|
| NOT READY | Mandatory requirements failed or remain unresolved | Continue onboarding remediation |
| CONDITIONALLY READY | Mandatory controls pass but accepted conditions remain | Proceed only within explicitly approved conditions |
| READY | All mandatory onboarding conditions pass and required human acceptance is recorded | Activate standard engineering lifecycle |

A recommendation of READY is not itself authorization. Human acceptance must be recorded.

---

# 14. TEMPLATE G – ONBOARDING ACCEPTANCE RECORD

**File:** `templates/acceptance-record.md`

```markdown
# Project Onboarding Acceptance Record

## 1. Project
- Project ID:
- Project Name:
- Repository:

## 2. Acceptance Basis
- Onboarding Report:
- FCP Version:
- FCP Hash Verification:
- Validation Evidence:
- Open Risks:

## 3. Decision

Select one:

- ACCEPTED
- ACCEPTED WITH OBSERVATIONS
- REQUIRES REVISION
- REJECTED

## 4. Conditions and Observations
| ID | Condition / Observation | Owner | Due Date |
|---|---|---|---|

## 5. Reserved Decisions
Record any approval that must remain with the Human Owner.

## 6. Decision Record
- Decision Maker:
- Decision Date:
- Approval Reference:
- Signature / Recorded Approval:
```

## 14.1 Acceptance Rules

- The Human Owner retains final acceptance authority under the factory governance model.
- ACCEPTED WITH OBSERVATIONS must not conceal a failed mandatory control.
- REQUIRES REVISION means remediation and re-validation are required.
- REJECTED means the project is not accepted into the factory operating model.
- Acceptance must be traceable to the onboarding report and evidence.
- Human acceptance does not override a failed non-waivable technical control.

---

# 15. TEMPLATE H – ENGINEERING HANDOVER

**File:** `templates/handover-record.md`

```markdown
# Project Engineering Handover

## 1. Project Identity
- Project ID:
- Project Name:
- Repository:
- Project Owner:

## 2. Onboarding Completion
- Onboarding Report:
- Acceptance Record:
- Accepted FCP Version:
- Validation Evidence:

## 3. Engineering Readiness
- Approved Project Charter:
- Approved Technical Baseline:
- Project Context:
- Applicable Security Controls:
- Applicable Quality Gates:
- GitHub and CI/CD Status:

## 4. Initial Engineering Backlog
| ID | Work Item | Priority | Owner | Dependency |
|---|---|---|---|---|
| EP-<CODE>-0001 | Standing maintenance EP (dependency updates) | — | Human Owner | Authorized at onboarding |

## 5. Open Risks and Conditions
| ID | Description | Owner | Target Resolution |
|---|---|---|---|

## 6. Operational Ownership
- Project Owner:
- Engineering Orchestrator:
- Technical Contacts:
- Escalation Contact:

## 7. Handover Confirmation
- Prepared By:
- Received By:
- Date:
- Reference:
```

## 15.1 Handover Rule

Following accepted onboarding and completed handover, the project may enter the standard engineering lifecycle defined by LAB-04.

Handover does not authorize skipping specification, architecture, quality gates, human approval points or other lifecycle requirements.

---

# 16. PROJECT MAINTENANCE AND FCP UPDATES

## 16.1 Maintenance Triggers

A project must review its onboarding baseline when one or more of the following occurs:

- FCP upgrade is proposed.
- Project architecture changes materially.
- Technology stack changes materially.
- Security or data classification changes.
- New external integrations are introduced.
- AI/ML functionality is introduced or materially changed.
- Deployment or operational model changes.
- Ownership or governance changes.
- Factory policy changes affect the project.

## 16.2 FCP Update Workflow

1. Identify the new approved FCP release and whether the Human Owner marked it mandatory.
2. Review the release notes and compatibility.
3. Human Owner starts the `factory-sync` workflow; `factory-sync upgrade` generates the changes and re-renders `settings.json`.
4. ID-SYNC opens the upgrade PR.
5. Review changes to factory-owned and project-owned files.
6. Run configuration integrity and applicable validation.
7. Obtain required Human Owner approval.
8. Merge only after all mandatory controls pass.
9. Record the adopted FCP version and update evidence.

Required validation by FCP change type (LAB-09 §09.11.2):

| FCP change | Project validation |
|---|---|
| PATCH | `factory/config-integrity`; CT scenarios for the changed components |
| MINOR | As PATCH, plus CT scenarios for added components and PV-24 |
| MAJOR | PV-11–PV-26 and the negative set (PV-F) |

## 16.3 Configuration Drift

A project must not silently diverge from the pinned FCP.

Any factory-owned file that fails hash verification must be investigated and resolved through the approved configuration change process.

Project-specific additions may extend the project baseline only where permitted. They must not weaken factory-owned controls.

## 16.4 Decommissioning

When a project is retired: record the Human Owner decision; export audit data with limited platform retention; uninstall ID-DEV, then ID-QA and ID-SYNC; revoke project-scoped credentials and environment secrets; archive the repository read-only, keeping `main`, `factory/evidence` and tags.

---

# 17. ONBOARDING ACCEPTANCE CRITERIA

## 17.1 Structural Acceptance

| ID | Criterion |
|---|---|
| POK-AC-01 | Kit purpose, scope and operating principles are defined |
| POK-AC-02 | Standard onboarding stages and exit conditions are defined |
| POK-AC-03 | Project intake and qualification templates are provided |
| POK-AC-04 | Project charter and technical baseline templates are provided |
| POK-AC-05 | Repository starter structure follows LAB-06 |
| POK-AC-06 | Factory and project configuration ownership is explicit |
| POK-AC-07 | FCP adoption procedure uses the approved sync mechanism |
| POK-AC-08 | GitHub and CI/CD setup preserves LAB-06 contracts |
| POK-AC-09 | Project validation checklist covers positive and negative controls |
| POK-AC-10 | Onboarding report and evidence index are defined |
| POK-AC-11 | Human acceptance record is provided |
| POK-AC-12 | Engineering handover record is provided |
| POK-AC-13 | FCP maintenance and update procedures are defined |
| POK-AC-14 | Bootstrap sequence B1–B8 and its log are defined |
| POK-AC-15 | Mixed-content files (`CLAUDE.md` import, generated settings) are handled as in LAB-09 §09.6.7 |
| POK-AC-16 | Classification worksheet maps classification to minimum controls |
| POK-AC-17 | Kit contains no factory-owned components |

## 17.2 Operational Acceptance

| ID | Criterion |
|---|---|
| POK-OA-01 | A project can complete intake using the supplied template |
| POK-OA-02 | Project qualification can establish applicability and open risks |
| POK-OA-03 | A project repository can be initialized from the documented baseline |
| POK-OA-04 | The approved FCP can be adopted through the prescribed process |
| POK-OA-05 | Factory configuration integrity can be verified |
| POK-OA-06 | Project-specific configuration can be added without weakening factory controls |
| POK-OA-07 | GitHub identities and permissions can be verified |
| POK-OA-08 | Required status checks can be verified |
| POK-OA-09 | Independent QA evidence can be generated and published correctly |
| POK-OA-10 | Prohibited agent actions are tested and blocked |
| POK-OA-11 | Project validation results are recorded with evidence |
| POK-OA-12 | Human acceptance can be recorded and traced |
| POK-OA-13 | Engineering handover can be completed with an initial backlog |
| POK-OA-14 | A new repository can be bootstrapped without deadlock and without agent activity before protections are active |
| POK-OA-15 | A pilot task passes end to end through the onboarded repository |

## 17.3 Cross-Document Consistency

| ID | Requirement |
|---|---|
| POK-CC-01 | Consistent with LAB-01 factory architecture |
| POK-CC-02 | Preserves LAB-02 governance policies |
| POK-CC-03 | Preserves LAB-03 roles, authority and identity boundaries |
| POK-CC-04 | Enters the lifecycle defined by LAB-04 |
| POK-CC-05 | Preserves LAB-05 Quality Gate semantics |
| POK-CC-06 | Uses LAB-06 configuration, FCP and artifact contracts |
| POK-CC-07 | Uses LAB-07 GitHub and CI/CD enforcement contracts |
| POK-CC-08 | Depends on accepted LAB-08 factory validation for final factory-backed activation |
| POK-CC-09 | Implements LAB-09 including §09.1.6, §09.1.7, §09.5.6, §09.6.7 and PV-01–PV-27 |

---

# 18. IMPLEMENTATION BACKLOG

The backlog turns this document into the executable kit in `onboarding-kit/`.

| ID | Work item | Deliverable | Dependency |
|---|---|---|---|
| POK-01 | Create `onboarding-kit/` with README and `kit-manifest.yaml` | Kit skeleton | This document approved |
| POK-02 | Intake, qualification templates and classification worksheet | Templates A, B, 5.3 | POK-01 |
| POK-03 | Charter and technical baseline templates | Template C | POK-01 |
| POK-04 | Project template (project-owned skeleton only) | `project-template/` | POK-01 |
| POK-05 | Project `CLAUDE.md`, `project-settings.json`, applicability and size-exclusion templates | Templates D, D2, E, E2 | POK-04 |
| POK-06 | Procedures and checklists incl. bootstrap log | `procedures/`, `checklists/` | POK-02–POK-05 |
| POK-07 | Report, acceptance and handover templates | Templates F, G, H | POK-01 |
| POK-08 | Project validation checklist and harness profile | PV-01–PV-27, negative set | LAB-08 harness (`tests/validation/`) |
| POK-09 | Confirm `factory-sync` commands `bootstrap`, `adopt`, `upgrade`, `verify`, `render-settings` | Tool readiness record | LAB-07 GH-01, GH-04 (`tools/factory-sync`) |
| POK-10 | Run the pilot onboarding (18.2) | Pilot evidence package, findings | POK-01–POK-09; LAB-07 implemented |
| POK-11 | Correct the kit from pilot findings | Kit 0.x update | POK-10 |
| POK-12 | Release kit 1.0 | Approved release, `CHANGELOG.md` entry | POK-11; Human Owner approval |

## 18.1 Implementation Sequence

- **Phase 1 – Documents and templates:** POK-01 to POK-03, POK-07.
- **Phase 2 – Repository and configuration assets:** POK-04 to POK-06.
- **Phase 3 – Tooling and validation:** POK-08, POK-09.
- **Phase 4 – Pilot and release:** POK-10 to POK-12.

## 18.2 Pilot Project

The pilot is a small, disposable project (for example `lab-pilot-hello`) onboarded with the kit. It may run while the factory is NOT READY, as part of LAB-08 validation. To exercise the kit fully, the pilot must include:

- a small web UI, so Independent QA can test desktop and mobile viewports;
- at least one service packaged as a Docker image and exposed through a versioned API, so image scanning, SBOM and contract tests apply;
- one security-relevant path (for example a login endpoint), so `factory/security` applies;
- one model-change path with a simple threshold file, so `factory/model-validation` and QG-05M apply;
- a `staging` and `production` environment pointing to non-customer targets.

CRAI Intel and Fraud Agent are onboarded only after kit release 1.0.

---

# 19. DEFINITION OF DONE

The Project Onboarding Kit is ready for operational release when:

1. All required templates and checklists are present.
2. The kit has been reviewed for consistency with the approved LAB baselines.
3. Factory and project configuration boundaries are unambiguous.
4. The FCP adoption process is executable using the approved tooling.
5. Project validation covers both allowed and prohibited behavior.
6. Evidence and acceptance records are traceable.
7. A pilot project has completed onboarding using the kit, including the bootstrap sequence and the pilot task.
8. Pilot findings have been resolved or explicitly accepted.
9. The Human Owner has approved the POK release.
10. `kit-manifest.yaml` records release 1.0.0 and the compatible FCP and LAB versions.

---

# 20. REVISION RECORD

| Version | Date | Summary |
|---|---|---|
| 0.1 | 19 Dec 2026 | Initial baseline. |

**End of Document**