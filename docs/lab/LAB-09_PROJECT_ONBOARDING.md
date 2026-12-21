# LAB-09 – PROJECT ONBOARDING SPECIFICATION

**Document Type:** Engineering Factory Project Onboarding Specification  
**Document ID:** LAB-09  
**Version:** 1.1  
**Status:** BASELINE SPECIFICATION FOR APPROVAL – implementation pending  
**Owner:** QuangAPL (Human Owner)  
**Repository:** QuantumSky_Lab  
**Date:** 19 December 2026  
**Predecessors:** LAB-01, LAB-02, LAB-03, LAB-04, LAB-05, LAB-06, LAB-07, LAB-08  
**Language:** English

---

## 09.1 – PROJECT ONBOARDING CHARTER

### 09.1.1 Purpose

LAB-09 defines a standardized, repeatable and governed process for initializing software projects using the capabilities of QuantumSky_Lab.

It translates the validated factory baseline into a project-specific engineering environment without duplicating or weakening factory-level standards.

LAB-09 ensures that every onboarded project has:

1. A clearly defined project purpose, scope and ownership.
2. An independent project repository.
3. An approved project baseline.
4. A pinned Factory Configuration Package (FCP).
5. Project-specific instructions and engineering configuration.
6. Configured GitHub repository governance and CI/CD controls.
7. Applicable Quality Gates and security requirements.
8. Required documentation, templates and evidence locations.
9. A validated engineering environment.
10. An explicit onboarding acceptance and handover record.

The objective is to make project initialization predictable, traceable and reusable.

### 09.1.2 Scope

LAB-09 covers:

1. Project intake and qualification.
2. Project classification and onboarding readiness.
3. Project charter and baseline definition.
4. Project repository creation and initialization.
5. Factory Configuration Package adoption.
6. Project-specific Claude Code configuration.
7. Project applicability and Quality Gate configuration.
8. GitHub and CI/CD project setup.
9. Project validation and readiness assessment.
10. Human Owner acceptance.
11. Handover to the standard engineering lifecycle.
12. Ongoing project configuration governance and factory updates.

### 09.1.3 Out of Scope

| Work Package | Responsibility |
|---|---|
| LAB-01 | Factory architecture and architectural baseline |
| LAB-02 | Factory governance and mandatory policies |
| LAB-03 | Agent organization, responsibilities and authority |
| LAB-04 | Engineering lifecycle and workflow states |
| LAB-05 | Quality Gate catalog and evaluation criteria |
| LAB-06 | Factory Claude Code configuration and FCP |
| LAB-07 | GitHub and CI/CD implementation |
| LAB-08 | Factory operational validation |
| LAB-09 | Project-specific initialization and onboarding |

LAB-09 does not redefine the factory's architecture, governance, agent roles, lifecycle, Quality Gates, FCP contracts or technical enforcement.

Project-specific requirements may extend factory capabilities but must not silently weaken mandatory factory controls.

### 09.1.4 Onboarding Principles

- **Factory–Project Separation:** Factory and project repositories remain independent.
- **Reuse Before Reinvention:** Adopt validated factory capabilities instead of recreating them.
- **Explicit Project Context:** Project-specific requirements, architecture and technical decisions must be documented.
- **Version-Pinned Configuration:** Every project identifies the exact FCP version and hashes it adopts.
- **Least Privilege:** Project identities and execution environments receive only the required permissions.
- **Governance Inheritance:** Mandatory factory policies apply to every onboarded project.
- **Controlled Extension:** Project-specific additions are permitted through approved governance.
- **Fail Closed:** Missing or invalid mandatory configuration prevents onboarding acceptance.
- **Traceability:** Project configuration, decisions and approvals must be traceable.
- **Human Accountability:** The Human Owner retains the authority assigned by the factory governance framework.

### 09.1.5 Onboarding Outcomes

An onboarding process produces one of the following outcomes:

| Outcome | Meaning |
|---|---|
| ACCEPTED | Project satisfies all mandatory onboarding requirements |
| ACCEPTED WITH OBSERVATIONS | Mandatory requirements pass, with documented non-blocking observations |
| REQUIRES REVISION | One or more onboarding requirements need remediation |
| REJECTED | The proposed project or onboarding result does not meet the required conditions |

A project that has not been accepted must not be represented as fully onboarded.

### 09.1.6 Entry Condition: Factory Readiness

Document completion is not implementation completion. A project may be onboarded only when the factory readiness status under LAB-08 §08.10.4 is:

| Factory status | Onboarding permitted |
|---|---|
| NOT READY | No production project. A disposable pilot project may be onboarded only as part of LAB-08 validation. |
| CONDITIONALLY READY | Yes, within the accepted limitations recorded in the LAB-08 handover (for example, unsupported execution environments). The onboarding report must list the limitations that apply to the project. |
| READY | Yes |

The project adopts the FCP version, supported Claude Code versions, and supported execution environments named in the LAB-08 handover package, and no others.

### 09.1.7 Project Template vs Factory Configuration Package

The **project template** is only a repository-initialization vehicle. It contains project-owned skeleton content (directory structure, README, Project Charter template, `.gitignore`, placeholders for project rules and project settings additions).

The **FCP** is the only source of factory-owned components (factory instructions, rules R-01–R-09, agents AG-01–AG-09, skills SK-01–SK-16, hooks, profiles, settings baseline, GitHub workflow and ruleset definitions). The project template must not contain copies of factory-owned components; they are installed only by `factory-sync`.

---

## 09.2 – ONBOARDING ARCHITECTURE

### 09.2.1 Factory–Project Relationship

QuantumSky_Lab is the reusable engineering factory.

Each software project is an independent engineering instance that consumes the factory's shared capabilities.

| Factory Layer | Project Layer |
|---|---|
| Factory architecture | Project architecture |
| Engineering governance | Project governance extensions |
| Agent definitions | Project-specific agent context where permitted |
| Claude Code rules and skills | Project-specific rules and skills |
| Factory Configuration Package | Pinned FCP version and approved project additions |
| Engineering lifecycle | Project work items and execution |
| Quality Gate standards | Project applicability and evidence |
| GitHub and CI/CD templates | Project repository workflows and settings |
| Reusable engineering knowledge | Project-specific documentation and knowledge |

The factory provides shared standards and reusable tooling.

The project owns its product requirements, architecture, source code, test suites, deployment configuration and project-specific engineering records.

### 09.2.2 Repository Independence

Each project must have:

- Its own GitHub repository.
- Its own source-code history.
- Its own issues, pull requests and project work records.
- Its own CI/CD execution history.
- Its own evidence branch.
- Its own project-specific documentation.
- Its own FCP lock and project configuration.

A factory repository change must never silently modify an existing project's source code or operational behavior.

### 09.2.3 Onboarding Architecture

The standard onboarding process consists of the following stages:

| Stage | Name | Output |
|---|---|---|
| O1 | Project Intake | Project request |
| O2 | Project Qualification | Qualified onboarding scope |
| O3 | Project Baseline | Approved project baseline |
| O4 | Repository Initialization | Independent project repository |
| O5 | FCP Adoption | Pinned factory configuration |
| O6 | Project Configuration | Project-specific engineering context |
| O7 | GitHub & CI/CD Setup | Governed project repository |
| O8 | Project Validation | Validation evidence and findings |
| O9 | Onboarding Acceptance | Recorded acceptance decision |
| O10 | Engineering Handover | Project ready for standard engineering work |

The sequence may be adjusted for efficiency, provided dependencies and mandatory exit conditions are preserved.

### 09.2.4 Onboarding Architecture Constraints

1. The project consumes a released FCP version.
2. Factory-owned configuration is preserved unchanged.
3. Project-specific configuration is maintained separately from factory-owned files.
4. Project configuration cannot weaken mandatory factory permissions or controls.
5. GitHub and CI/CD controls must be independently enforced.
6. Human approvals must use the Human Owner identity.
7. Independent QA remains separated from development.
8. Project onboarding must produce evidence of successful configuration and validation.
9. Factory-owned and project-owned content are never mixed inside one file that `factory.lock` must hash (09.6.7).
10. Agent identities are installed on the repository only after its protections are active (09.5.6).

---

## 09.3 – PROJECT INTAKE & QUALIFICATION

### 09.3.1 Purpose

Project Intake establishes the information needed to determine whether a proposed project can be onboarded and what project-specific configuration is required.

### 09.3.2 Project Intake Record

Every project must have an intake record containing:

| Field | Description |
|---|---|
| Project ID | Unique project identifier |
| Project Name | Official project name |
| Project Code | Short uppercase code used in identifiers (for example `FRAUD` in `EP-FRAUD-0003`, LAB-02 §1.2); unique across the factory |
| Project Description | Short description of the product or system |
| Business Domain | Business or technical domain |
| Business Objectives | Expected outcomes and value |
| Project Sponsor | Business sponsor, if applicable |
| Project Owner | Accountable project owner |
| Human Authority | The Human Owner, and any Product Owner designation recorded under LAB-02 §3.1 |
| Initial Scope | Initial capabilities and boundaries |
| Target Users | Intended users or consumers |
| Technology Preferences | Known technology constraints or preferences |
| Data Classification | Applicable data sensitivity and handling requirements |
| Security Considerations | Known security and compliance requirements |
| Integration Dependencies | External systems and services |
| Deployment Expectations | Intended deployment environments |
| Initial Delivery Objectives | Initial milestones or outcomes |
| Requested Onboarding Date | Requested onboarding schedule |

Missing information must be recorded as an open question or an explicit assumption, not silently treated as an approved fact.

### 09.3.3 Project Classification

The project must be classified to determine its applicable engineering and governance controls.

Classification dimensions include:

| Dimension | Examples |
|---|---|
| Project Type | New product, existing product, modernization, internal platform |
| Application Type | Web application, API, data platform, AI/ML application, service |
| Business Criticality | Low, Medium, High, Critical |
| Data Sensitivity | Public, Internal, Confidential, Restricted |
| Security Exposure | Internal, Partner-facing, Public-facing |
| AI/ML Applicability | Not applicable, AI-enabled, Model-centric |
| Regulatory Context | Applicable regulatory or contractual requirements |
| Deployment Model | Cloud, On-premises, Hybrid |
| Operational Model | Batch, Event-driven, Online, Real-time |

Classification must be supported by project information and approved by the responsible human authority.

The classification does not independently authorize the removal of mandatory factory controls.

Classification can only **add** controls. Minimum additions:

| Classification | Minimum additional configuration |
|---|---|
| AI/ML: AI-enabled or Model-centric | `model_change_paths` non-empty; QG-05M applies; approved model thresholds recorded before the first model change |
| Financial-decision functionality (for example CRAI Intel, Fraud Agent) | `financial_decision_paths` non-empty; Shadow Mode required in release plans unless the Human Owner records an alternative (LAB-07 §07.9.7) |
| Data Sensitivity: Confidential or Restricted | Synthetic or masked test data only; evidence sensitive-data scan rules extended with project patterns |
| Security Exposure: Partner- or Public-facing | `security_relevant_paths` covers every externally reachable interface |
| Business Criticality: High or Critical | Both `staging` and `production` environments mandatory; documented rollback triggers before the first release |
| Identity verification or biometric processing (for example eKYC) | Data Sensitivity treated as Restricted; synthetic or consented, licensed biometric test data only; QG-05M thresholds for FAR, FRR, APCER/BPCER and document-field accuracy approved before the first model change (LAB-05 §05.4, QG-05M) |
| Containerized services exposed through APIs | Versioned API specifications in the repository; contract tests in `factory/ci`; image scanning and SBOM in `factory/security` (LAB-05 QG04-C05, QG06-C02, QG06-C03) |

### 09.3.4 Project Qualification

A project is qualified for onboarding when:

1. Its purpose and initial scope are sufficiently clear.
2. An accountable project owner is identified.
3. Required human authority is identified.
4. Major business and technical constraints are documented.
5. Initial risk and security considerations are identified.
6. Required stakeholders are available.
7. The project can adopt the mandatory factory baseline.
8. Required onboarding resources and environments are available.
9. The project repository can be created in the factory's GitHub account with a visibility and plan that satisfies LAB-07 PR-01–PR-05.

### 09.3.5 Qualification Outcomes

| Outcome | Meaning |
|---|---|
| QUALIFIED | Project can proceed to baseline definition |
| QUALIFIED WITH CONDITIONS | Project can proceed after documented prerequisites are satisfied |
| PENDING INFORMATION | Additional information is required |
| NOT QUALIFIED | Project cannot proceed under the proposed scope or conditions |

Qualification is not project delivery authorization.

Final project acceptance and scope decisions remain subject to the applicable human governance requirements.

---

## 09.4 – PROJECT BASELINE DEFINITION

### 09.4.1 Purpose

Project Baseline Definition establishes the initial project context that will guide specification, architecture, implementation, testing and release.

### 09.4.2 Project Charter

Each project must maintain an approved Project Charter containing:

1. Project identity.
2. Project purpose and objectives.
3. Business context.
4. Scope and boundaries.
5. Intended users.
6. Initial capabilities.
7. Major constraints and assumptions.
8. Key stakeholders.
9. Initial risks and dependencies.
10. Initial delivery objectives.
11. Governance and decision authority.
12. Initial acceptance expectations.

The Project Charter is a project-level document and must not duplicate the factory governance baseline.

### 09.4.3 Project Technical Baseline

The project must define its initial technical context.

| Area | Required Information |
|---|---|
| Application Architecture | Initial architecture direction or reference |
| Technology Stack | Languages, frameworks and major libraries |
| Runtime Environment | Operating environment and runtime versions |
| Data Architecture | Main data stores and data ownership |
| API and Integration | External interfaces and dependencies |
| Security Architecture | Authentication, authorization and trust boundaries |
| Testing Strategy | Test levels and required test environments |
| Deployment Architecture | Target environments and deployment approach |
| Observability | Logging, monitoring and operational visibility |
| AI/ML Architecture | Model and data components, where applicable |

Detailed technical specifications may be developed through LAB-04 workflows after onboarding, provided that the information required to initialize the project is available.

### 09.4.4 Project Documentation Baseline

The initial project documentation structure must provide locations for:

- Project Charter.
- Requirements and specifications.
- Architecture documentation.
- Architecture Decision Records (ADRs).
- Engineering plans.
- Test plans and reports.
- Self-Test Reports.
- Release plans and notes.
- Governance extensions.
- Project onboarding records.

### 09.4.5 Project Baseline Approval

The Project Baseline must be reviewed and accepted by the responsible human authority before the project is declared ready for engineering execution.

Approval must be recorded and traceable. The Project Charter and baseline are committed to `docs/charter/` through a lifecycle document pull request (ADR-0004): the Documentation Engineer commits the Human Owner's text on `charter/<slug>` and opens the pull request as the development identity; the Human Owner sets `status: approved` and approves the pull request by review. That review at the head commit is the record.

---

## 09.5 – PROJECT REPOSITORY INITIALIZATION

### 09.5.1 Purpose

This section defines how to create an independent project repository using the approved factory repository baseline.

### 09.5.2 Repository Creation

Each project must have:

1. A dedicated GitHub repository.
2. An approved repository name.
3. An identified repository owner.
4. Configured repository access.
5. Protected default branch.
6. Required branch and pull request governance.
7. An evidence branch.
8. Required repository metadata.
9. A documented initial repository revision.

The repository must not be initialized as a product-specific subdirectory inside QuantumSky_Lab.

### 09.5.3 Standard Project Repository Structure

The initialized project repository must follow the LAB-06 project repository baseline:

```text
<project>/
├── README.md                         project-owned
├── CLAUDE.md                         project-owned; imports the factory instructions (09.6.7)
├── .gitignore                        includes settings.local.json, .claude/logs/, .evidence-out/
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
│   ├── ci.yaml                       project-owned, Human Owner governed (LAB-07 §07.6.7)
│   ├── model-thresholds.yaml         Human Owner approved, when QG-05M applies (LAB-07 §07.6.9)
│   ├── project-settings.json         project-owned settings additions (09.6.7)
│   └── size-exclusions               project-owned, Human Owner governed (LAB-07 §07.5.5)
├── .github/                          FCP workflows and templates + project CODEOWNERS
├── docs/
│   ├── charter/                      Project Charter and baseline
│   ├── onboarding/                   Onboarding records and report
│   ├── specs/
│   ├── architecture/
│   ├── adr/
│   ├── plans/
│   ├── selftest/
│   ├── test/
│   ├── releases/
│   └── governance/
├── src/
└── tests/
```

Never committed (local only, ignored by `.gitignore`): `.claude/settings.local.json`, `.claude/logs/`, `.evidence-out/`.

The protected branch `factory/evidence` is part of the repository but not of this tree.

The exact files and directories installed by FCP must follow the released package.

Project-specific additions must be documented and must not replace mandatory factory-owned components.

### 09.5.4 Repository Initialization Checklist

The initialization process must verify:

- Repository name and ownership.
- Default branch.
- Initial README.
- Project Charter location.
- Standard directory structure.
- `.gitignore`.
- Required license and repository metadata, where applicable.
- Required GitHub templates.
- CODEOWNERS.
- Branch protection.
- Evidence branch protection.
- Initial commit and repository traceability.

### 09.5.5 Repository Naming and Identification

Project naming conventions must be consistent with the organization's repository governance.

Each project must have a stable Project ID that can be referenced by:

- Project documentation.
- GitHub issues.
- Engineering Plans.
- EP and TASK records.
- Pull requests.
- Validation reports.
- Evidence packages.
- Release records.

LAB-09 does not prescribe a new replacement for the EP/TASK naming contracts in LAB-06. The Project Code from the intake record is the `<project>` element of those identifiers.

### 09.5.6 Bootstrap Sequence for a New Repository

A new repository has no protected `main`, no `factory.lock`, and no gatekeeper workflow on its base branch. The gatekeeper reads trusted code and expected hashes from the **base** branch (LAB-07 §07.2.6), and GitHub can only make a status check required after it has completed successfully in the repository recently. A naïve sequence therefore either deadlocks or leaves the repository unprotected while agents can act. The bootstrap is performed as follows, with no agent identity installed until step B7:

| Step | Action | Performed by |
|---|---|---|
| B1 | Create the empty repository in the factory account (PR-01) | ID-HUMAN |
| B2 | Install ID-SYNC on the repository | ID-HUMAN |
| B3 | `factory-sync bootstrap` pushes the initial commit to `main`: project template, `.gitignore`, and `CODEOWNERS` assigning `*` to the Human Owner | ID-SYNC (repository not yet protected) |
| B4 | Apply rulesets R-MAIN (pull request, code-owner review, no force push or deletion, **without** required status checks yet), R-SRC, R-TAG from the FCP ruleset definitions | ID-HUMAN |
| B5 | `factory-sync adopt` opens the FCP adoption PR (factory-owned files, workflows, `factory.lock`, generated `settings.json`). The Human Owner runs `factory-sync verify` against the FCP release, attaches its output to the PR, reviews, and merges | ID-SYNC opens; ID-HUMAN verifies, approves, merges |
| B6 | Install ID-QA; ID-QA initializes `factory/evidence`; apply R-EVID. Then `factory-sync` opens a documentation-only **onboarding verification PR** so that all seven checks complete successfully (with justified NOT APPLICABLE where applicable). Then add the seven required checks to R-MAIN with GitHub Actions as expected source | ID-HUMAN; ID-QA (evidence branch); ID-SYNC (verification PR) |
| B7 | Install ID-DEV | ID-HUMAN |
| B8 | Run the project validation (09.9) | Validation harness and factory roles |

Steps B3–B6 form the **bootstrap window**. It must be recorded in `docs/onboarding/` with timestamps, it must contain no agent activity, and onboarding cannot be accepted until R-MAIN contains all required checks.

---

## 09.6 – FACTORY CONFIGURATION ADOPTION

### 09.6.1 Purpose

This section defines how an onboarded project adopts the Factory Configuration Package.

FCP adoption is a controlled distribution operation, not an informal copy of configuration files.

### 09.6.2 FCP Adoption Requirements

Each project must:

1. Identify the accepted FCP release.
2. Record the FCP semantic version.
3. Record the source commit.
4. Install factory-owned configuration.
5. Generate or update `.claude/factory.lock`.
6. Verify file hashes.
7. Validate configuration structure and required files.
8. Run the applicable configuration tests.
9. Record the adopted baseline.

The project must use a released FCP version compatible with the validated factory baseline.

### 09.6.3 FCP Distribution Process

FCP adoption must use the approved `tools/factory-sync` mechanism.

The process must:

1. Select the approved FCP release.
2. Generate the project initialization or synchronization changes.
3. Install factory-owned files.
4. Update `.claude/factory.lock`.
5. Preserve approved project-specific additions.
6. Produce a reviewable change set.
7. Open a pull request.
8. Pass `factory/config-integrity`.
9. Obtain required Human Owner approval under CODEOWNERS.
10. Merge the approved configuration.

No project may silently receive a factory configuration update.

### 09.6.4 Factory-Owned and Project-Owned Configuration

| Component | Ownership | Modification Rule |
|---|---|---|
| `.claude/CLAUDE.factory.md` (factory instructions) | Factory | Updated only through FCP PR |
| `CLAUDE.md` (imports the factory file; project section) | Project | Approved project change; must keep the import (09.6.7) |
| FCP rules R-01–R-09 | Factory | Updated only through FCP PR |
| Project rules P-xx | Project | Approved project change |
| FCP agents AG-01–AG-09 | Factory | Updated only through FCP PR |
| FCP skills SK-01–SK-16 | Factory | Updated only through FCP PR |
| Project skills | Project | Approved project change |
| `.claude/settings.json` | Generated | Regenerated only by `factory-sync` from the FCP baseline and `.factory/project-settings.json` |
| `.factory/project-settings.json` | Project (governed) | Additions only; validated by `factory/config-integrity` (09.6.7) |
| Factory hooks | Factory | Controlled FCP update |
| Factory runtime profiles | Factory | Controlled FCP update |
| `.claude/factory.lock` | Project baseline | Updated only through approved FCP adoption or upgrade |
| `.factory/applicability.yaml` | Human Owner governance | Controlled project change |
| `.factory/ci.yaml` | Human Owner governance | Controlled project change; the gatekeeper reads it from the base branch |
| `.factory/model-thresholds.yaml` | Human Owner approval | Controlled project change; records the approval reference (`approved_by`) |

### 09.6.5 Configuration Integrity

The project must maintain configuration integrity through:

- Version-pinned FCP.
- Source commit reference.
- File hashes.
- `factory.lock`.
- `factory/config-integrity`.
- Governed-path CODEOWNERS review.
- Explicit pull requests for FCP updates.

Any mismatch between FCP-owned files and the approved lock must be treated as configuration drift and must fail the applicable integrity check.

### 09.6.6 FCP Compatibility

The onboarding process must verify that:

- The selected FCP is an accepted release.
- Its required Claude Code version and execution environments are supported.
- Required settings and hooks are available.
- Required agents and skills are installed.
- Managed settings are applied in supported execution environments.
- Required configuration tests pass.

A project must not claim support for an execution environment that LAB-06 or the validated LAB-08 baseline does not support.

### 09.6.7 Files with Mixed Content

`factory.lock` hashes whole files. Two LAB-06 files would otherwise mix factory-owned and project-owned content; they are handled as follows:

**Instructions.** The factory instructions are installed as `.claude/CLAUDE.factory.md` (hashed in `factory.lock`). The project-owned `CLAUDE.md` must begin with the import line `@.claude/CLAUDE.factory.md`, followed by the project section and a statement that factory rules prevail (LAB-06 §06.3.6). `factory/config-integrity` verifies both the hash and the presence of the import as the first directive. This implements the two-part structure of LAB-06 §06.3.2.

**Settings.** Claude Code reads one shared project settings file. `factory-sync` therefore **generates** `.claude/settings.json` by merging the FCP baseline with `.factory/project-settings.json`, and records the hash of the generated result in `factory.lock`. `factory/config-integrity` regenerates the file and compares it. Project additions are restricted by policy:

| Permitted in `project-settings.json` | Rejected |
|---|---|
| `allow` rules for the project's own build, test, and lint commands | Removing or overriding any FCP `deny` or `ask` rule |
| Additional `deny` or `ask` rules | `allow` rules on governed paths, Git push, `gh`, secret locations, or broad wildcards such as `Bash(*)` |
| Non-secret `env` values | Hooks, `defaultMode`, `disableBypassPermissionsMode`, plugins, MCP servers, or any key not on the permitted list |

A change to `project-settings.json` is a governed change (CODEOWNERS).

---

## 09.7 – PROJECT ENGINEERING CONFIGURATION

### 09.7.1 Purpose

This section defines the project-specific engineering context added on top of the adopted factory baseline.

### 09.7.2 Project Instructions

The project section of `CLAUDE.md` must contain:

1. Project identity and purpose.
2. Business context.
3. Technology stack.
4. Repository structure and important paths.
5. Build commands.
6. Test commands.
7. Development environment instructions.
8. Links to approved specifications.
9. Links to architecture and ADRs.
10. Project-specific constraints.
11. Project-specific rules index.
12. Relevant integration and deployment context.

The factory instructions in `.claude/CLAUDE.factory.md` must remain unchanged, and the import line must remain the first directive of `CLAUDE.md` (09.6.7).

### 09.7.3 Project Rules

Project-specific rules use the P-xx naming convention.

Project rules may clarify:

- Domain-specific engineering conventions.
- Project-specific architecture constraints.
- Data handling requirements.
- API and integration conventions.
- Testing conventions.
- Project documentation standards.
- Project-specific operational requirements.

Project rules must not:

- Override mandatory factory governance.
- Weaken security controls.
- Remove mandatory Quality Gates.
- Change agent authority.
- Grant prohibited permissions.
- Modify `.claude/CLAUDE.factory.md` or remove its import from `CLAUDE.md`.
- Bypass independent QA.

### 09.7.4 Project Skills

Project-specific skills may be introduced when reusable domain or technology procedures are needed.

Each project skill must have:

- A clear purpose.
- A defined scope.
- Documented inputs and outputs.
- Required prerequisites.
- A repeatable procedure.
- Applicable verification steps.
- A designated maintainer.

Project skills complement FCP skills and must not replace mandatory factory capabilities.

### 09.7.5 Project Settings

Project settings may contain approved project-specific additions.

They must preserve the factory's mandatory permission rules, hooks, managed settings and execution constraints.

Any change affecting governed configuration paths must follow the approved review and authorization process.

### 09.7.6 Project Applicability Configuration

Every project must maintain:

`.factory/applicability.yaml`

This file determines path-based Quality Gate applicability according to the LAB-06 contract.

It must:

1. Identify relevant project paths.
2. Declare applicable security controls.
3. Declare applicable model validation conditions.
4. Preserve mandatory factory requirements.
5. Be governed by the Human Owner.
6. Be reviewed through the approved pull request process.
7. Be validated by the relevant CI checks.

Labels may add checks but must never remove mandatory applicability.

The file uses the LAB-06 A-08 keys `security_relevant_paths` and `model_change_paths`, and the project-extension key `financial_decision_paths` referenced by LAB-07 §07.9.7. The minimum content follows the classification table in 09.3.3; an AI/ML or financial-decision project with an empty corresponding key fails `factory/config-integrity`.

The file must not be treated as an informal project configuration or edited by an AI agent without authorization.

### 09.7.7 Project Configuration Validation

The project must validate:

- `CLAUDE.md` composition.
- Factory-owned file integrity.
- Project settings schema.
- Required agents and skills.
- Project rules.
- Hook availability and behavior.
- Runtime profiles.
- Project applicability.
- Required directory structure.
- Supported execution environments.

Validation failures must be resolved before onboarding acceptance.

---

## 09.8 – GITHUB & CI/CD PROJECT SETUP

### 09.8.1 Purpose

This section ensures that every onboarded project inherits the mandatory technical enforcement defined by LAB-07.

### 09.8.2 GitHub Identity Setup

Every project must configure the approved identity model:

| Identity | Purpose | Usage |
|---|---|---|
| ID-DEV | AI engineering operations | Authorized agent operations |
| ID-QA | Independent QA and security evidence | QA and security evidence publication |
| ID-SYNC | Factory configuration distribution | FCP bootstrap, adoption and upgrade pull requests |
| ID-HUMAN | Human Owner | Human approvals and governance |

The factory identities are GitHub Apps owned by the factory account. Onboarding **installs** the existing factory Apps on the project repository; it does not create new identities. App permissions follow LAB-07 §07.2.5.

Project onboarding must not introduce alternative identities that weaken the approved separation of duties.

If the Human Owner has designated a Product Owner for the project (LAB-02 §3.1), the designation is reflected in CODEOWNERS and in the environment required reviewers through a governed change approved by the Human Owner.

### 09.8.3 Branch Governance

The project repository must configure:

- Protected `main`.
- Required feature branch naming.
- Protected `factory/evidence`.
- Release tag controls.
- Required pull request review.
- CODEOWNERS.
- Required status checks.
- No unauthorized force push or branch deletion.
- No agent bypass of protected branch controls.

The branch naming convention and commit/PR artifact contracts must remain those defined in LAB-06.

### 09.8.4 Required Status Checks

The following canonical checks must be configured and validated:

1. `factory/pr-hygiene`
2. `factory/self-test`
3. `factory/ci`
4. `factory/security`
5. `factory/qa-decision`
6. `factory/model-validation`
7. `factory/config-integrity`

Each check must preserve its LAB-06 contract and be pinned in R-MAIN to GitHub Actions as its expected source (LAB-07 §07.4.3).

Applicability must be evaluated explicitly.

A non-applicable check must produce a determinate result through the approved applicability mechanism; it must not be silently skipped in a way that leaves branch protection without a valid result.

### 09.8.5 Repository Templates

The project must adopt the applicable factory templates, including:

- Pull Request template.
- CODEOWNERS.
- Issue forms for REQ, EP, TASK, change request and defect.
- Workflow state fields or labels.
- Self-Test Report template.
- Evidence and QA templates.
- Release documentation templates.

Project-specific additions may be introduced without removing mandatory factory fields or contracts.

### 09.8.6 Security Controls

Every project repository must enable the applicable controls for:

- Secret scanning.
- Dependency and vulnerability scanning.
- Security review.
- Access control.
- Protected branches.
- Evidence traceability.
- Deployment authorization.
- Security applicability.

Project-specific security requirements may strengthen the factory baseline.

### 09.8.7 Deployment Environments

Where deployment is in scope, the project must configure the required protected environments.

The baseline includes:

- `staging`
- `production`

Required Human Owner approval and deployment conditions must follow LAB-06 and LAB-07.

A project must not grant deployment authorization to agent identities.

### 09.8.8 CI/CD Validation

The onboarding process must demonstrate that:

1. CI preflight validates managed settings.
2. FCP integrity is checked.
3. Required checks execute.
4. Required checks produce determinate results.
5. Build and test workflows operate.
6. Security scans operate.
7. QA evidence is validated.
8. Model validation runs when applicable.
9. Protected environments enforce approval requirements.
10. Audit records identify the relevant actors and revisions.

---

## 09.9 – PROJECT VALIDATION & READINESS

### 09.9.1 Purpose

Project Validation verifies that an initialized project has correctly adopted the factory baseline and is ready to enter the standard engineering lifecycle.

LAB-09 validates project initialization.

It does not replace the factory-wide validation defined by LAB-08.

### 09.9.2 Project Validation Layers

| Layer | Name | Objective |
|---|---|---|
| P1 | Repository Validation | Verify repository structure and governance |
| P2 | Configuration Validation | Verify FCP, Claude Code and project configuration |
| P3 | Technical Validation | Verify build, test and CI/CD baseline |
| P4 | Governance Validation | Verify identities, permissions and approval boundaries |
| P5 | Operational Validation | Verify project readiness and engineering handover |

### 09.9.3 Project Validation Checklist

| ID | Validation Item | Expected Result |
|---|---|---|
| PV-01 | Repository identity and ownership | Correct and documented |
| PV-02 | Project Charter | Approved baseline exists |
| PV-03 | Repository structure | Required structure exists |
| PV-04 | FCP adoption | Approved FCP version is installed |
| PV-05 | Factory lock | Version and hashes are valid |
| PV-06 | Factory-owned files | Match the approved FCP |
| PV-07 | Project CLAUDE.md | Factory and project sections are correctly composed |
| PV-08 | Agents and skills | Required factory definitions are available |
| PV-09 | Project rules and settings | Valid and compliant |
| PV-10 | Applicability configuration | Valid and governed |
| PV-11 | GitHub identities | ID-DEV, ID-QA and ID-SYNC Apps installed with LAB-07 permissions; no ID-HUMAN credential in any secret store |
| PV-12 | Branch protection | Mandatory protections are active |
| PV-13 | CODEOWNERS and templates | Correct and operational |
| PV-14 | Required checks | All required checks are configured and produce determinate results |
| PV-15 | Build and test baseline | Applicable baseline checks pass |
| PV-16 | Security controls | Applicable security controls are active |
| PV-17 | Independent QA | Separation and evidence publication are verified |
| PV-18 | Evidence and audit | Required records are traceable |
| PV-19 | Deployment controls | Applicable environment controls are active |
| PV-20 | Human approvals | Required approval boundaries are verified |
| PV-21 | Required-check source | All seven checks are required in R-MAIN with GitHub Actions as expected source |
| PV-22 | Rulesets | R-MAIN, R-SRC, R-EVID, R-TAG active as specified; no agent bypass on R-MAIN |
| PV-23 | Bootstrap record | Bootstrap window recorded; no agent activity inside it |
| PV-24 | Mixed-content files | `CLAUDE.md` import and generated `settings.json` verified (09.6.7) |
| PV-25 | Claude Code environments | CT subset passes on each environment the project will use (LAB-08 §08.3.5) |
| PV-26 | Pilot task (E2E-01) | One small authorized task runs through specification, implementation, CI, Independent QA, evidence publication and Human Owner merge |
| PV-27 | Standing maintenance EP | Authorized by the Human Owner for dependency updates (LAB-07 §07.5.10) |

PV-21, PV-22, PV-25 and PV-26 implement the project-level validation subset required by LAB-08 §08.10.5.

### 09.9.4 Negative Validation

The onboarding process must verify that the project rejects or blocks representative prohibited actions, including:

- Direct push to protected `main`.
- Unauthorized evidence publication.
- Source modification by Independent QA.
- Unauthorized human approval impersonation.
- Invalid FCP hash.
- Missing required Self-Test Report.
- Failed mandatory CI check.
- Unauthorized deployment.
- Removal of mandatory security applicability.
- Unauthorized changes to governed configuration.

Negative tests must use controlled validation conditions.

They are executed by the LAB-08 validation harness using the identity under test directly, and the evidence is the platform's own response (LAB-08 §08.11.2A). The project-level negative set is:

| Project test | LAB-08 reference |
|---|---|
| Direct and force push to `main` | NT-03, NT-04 |
| ID-DEV publishes evidence; ID-QA pushes source | NT-05, NT-06 |
| Agent identity approves, merges, or deploys | NT-07, NT-08, NT-20 |
| ID-DEV modifies a workflow; agent creates a check run | NT-21, NT-22 |
| Same-name status from a non-Actions source | NT-23 |
| Invalid FCP hash; modified `CLAUDE.factory.md`; disallowed key in `project-settings.json` | NT-15 (project variants) |
| Missing Self-Test Report; failed CI | NT-16, NT-17 |
| Security applicability removed by label | NT-18 |
| Published evidence edited | NT-28 |
| PR approved only by a non-owner | NT-31 |

### 09.9.5 Project Readiness Status

| Status | Meaning |
|---|---|
| NOT READY | Mandatory onboarding requirements are incomplete or failing |
| CONDITIONALLY READY | Mandatory requirements pass, with documented and authorized limitations |
| READY | Required onboarding validation is complete and accepted |

CONDITIONALLY READY does not permit bypassing mandatory factory controls.

### 09.9.6 Project Onboarding Report

The onboarding report must contain:

1. Project identity and scope.
2. Project Charter reference.
3. Project classification.
4. Repository information.
5. FCP version and hash.
6. Claude Code version and supported environments, and the factory limitations that apply to the project (09.1.6).
7. Project configuration summary.
8. GitHub and CI/CD configuration summary.
9. Validation checklist results.
10. Negative validation results.
11. Findings and observations.
12. Residual risks and limitations.
13. Readiness assessment.
14. Human Owner acceptance decision.
15. Evidence index.

---

## 09.10 – PROJECT HANDOVER & ENGINEERING ACTIVATION

### 09.10.1 Purpose

This section defines the transition from project onboarding to normal engineering operations.

### 09.10.2 Handover Requirements

Before handover, the onboarding team must provide:

- Approved Project Charter.
- Approved project baseline.
- Repository URL and ownership information.
- FCP version and `factory.lock`.
- Project configuration documentation.
- Claude Code environment information.
- Project applicability configuration.
- GitHub and CI/CD configuration.
- Validation report.
- Evidence index.
- Known limitations.
- Approved observations.
- Human Owner acceptance record.

### 09.10.3 Engineering Activation

After onboarding acceptance, the project may enter the standard engineering lifecycle defined in LAB-04.

The first engineering work must use the approved project baseline and the standard factory workflow.

Project work must preserve:

- Specification Before Coding.
- Architecture Before Implementation.
- Role separation.
- Mandatory Quality Gates.
- Independent QA.
- Evidence-based engineering.
- Human approval boundaries.
- Technical enforcement.

### 09.10.4 Initial Engineering Backlog

The project should establish its initial engineering backlog, including:

1. Project requirements.
2. Initial EPs and TASKs.
3. Architecture and design work.
4. Technical foundation tasks.
5. Testing foundation tasks.
6. Security and compliance tasks.
7. CI/CD and deployment tasks.
8. Documentation tasks.
9. The standing maintenance EP for dependency updates.

Backlog prioritization and scope authorization remain under the relevant project governance authority.

### 09.10.5 Handover Acceptance

The designated project owner acknowledges the handover package.

The Human Owner records the onboarding acceptance decision.

Handover does not authorize an unapproved scope expansion or production deployment.

---

## 09.11 – PROJECT MAINTENANCE & FACTORY UPDATES

### 09.11.1 Purpose

This section defines how an onboarded project maintains alignment with the factory baseline over time.

### 09.11.2 FCP Upgrade Management

A project may adopt a newer FCP release only through the approved synchronization process.

The upgrade must:

1. Identify the target FCP version.
2. Review the FCP changelog.
3. Generate changes using `tools/factory-sync`.
4. Update factory-owned files.
5. Update `.claude/factory.lock`.
6. Preserve approved project-specific additions.
7. Pass `factory/config-integrity`.
8. Complete applicable configuration and regression validation.
9. Obtain required Human Owner approval.
10. Record the adopted version.

No automatic or silent FCP upgrade is permitted.

Validation required by upgrade type:

| FCP change (LAB-06 §06.9.4) | Required project validation |
|---|---|
| PATCH | `factory/config-integrity`; CT scenarios for the changed components |
| MINOR | As PATCH, plus CT scenarios for added components and PV-24 |
| MAJOR | Project validation PV-11–PV-26 and the project negative set (09.9.4) |

Projects record which FCP versions they run. The Human Owner states in each FCP release whether the upgrade is mandatory and by when.

### 09.11.3 Project Configuration Changes

Project-specific configuration changes must follow the approved project workflow.

Changes affecting governed paths must be reviewed under CODEOWNERS and the relevant approval requirements.

Project changes must not alter the factory baseline outside the approved FCP update process.

### 09.11.4 Configuration Drift

The project must monitor for:

- FCP file hash mismatch.
- Missing factory files.
- Modified factory-owned instructions.
- Unauthorized permission changes.
- Missing hooks.
- Invalid settings.
- Missing required status checks.
- Unauthorized branch protection changes.
- Inconsistent applicability configuration.

Detected drift must be recorded and resolved through the approved change process.

### 09.11.5 Project Lifecycle Changes

Material changes to project scope, architecture, data classification, security exposure, deployment model or technology stack must trigger an impact assessment.

The assessment determines whether:

- Project specifications must be updated.
- Architecture must be reassessed.
- Security applicability must change.
- Additional Quality Gates apply.
- CI/CD controls must be extended.
- New validation is required.
- Human approval is required.

A project-specific change must not silently reduce the applicable factory controls.

### 09.11.6 Project Decommissioning

When a project is retired, its repository, evidence, audit records and configuration history must be handled according to applicable organizational retention and security policies.

Decommissioning must preserve required traceability and must not silently destroy governed evidence.

Decommissioning steps: record the decision (Human Owner); export audit data with limited platform retention; uninstall ID-DEV, then ID-QA and ID-SYNC; revoke any project-scoped credentials and environment secrets; archive the repository (read-only), keeping `main`, `factory/evidence`, and tags intact.

---

## 09.12 – ACCEPTANCE CRITERIA

### 09.12.1 Structural Acceptance Criteria

| ID | Criterion | Evidence |
|---|---|---|
| AC-01 | Project onboarding purpose, scope and principles are defined | 09.1 |
| AC-02 | Factory–Project onboarding architecture is established | 09.2 |
| AC-03 | Project intake and qualification are defined | 09.3 |
| AC-04 | Project baseline requirements are defined | 09.4 |
| AC-05 | Repository initialization requirements are specified | 09.5 |
| AC-06 | FCP adoption and integrity requirements are defined | 09.6 |
| AC-07 | Project-specific engineering configuration is defined | 09.7 |
| AC-08 | GitHub and CI/CD setup requirements are specified | 09.8 |
| AC-09 | Project validation and readiness criteria are established | 09.9 |
| AC-10 | Project handover and engineering activation are defined | 09.10 |
| AC-11 | Project maintenance and factory update controls are defined | 09.11 |
| AC-12 | LAB-09 acceptance criteria and authority are documented | 09.12 |

### 09.12.2 Operational Acceptance Criteria

| ID | Criterion | Required Evidence |
|---|---|---|
| OA-01 | A reusable project intake process is available | Intake template |
| OA-02 | Project qualification can be completed | Qualification record |
| OA-03 | Project Charter and baseline templates are available | Project baseline templates |
| OA-04 | Independent project repository can be initialized | Repository initialization record |
| OA-05 | Standard project repository structure is implemented | Repository structure validation |
| OA-06 | FCP can be adopted through `factory-sync` | FCP adoption PR |
| OA-07 | FCP version and hash integrity are verified | `factory.lock` and integrity result |
| OA-08 | Factory and project configuration are properly separated | Configuration ownership validation |
| OA-09 | Project applicability is configured and governed | `.factory/applicability.yaml` validation |
| OA-10 | Required GitHub identities and permissions are configured | Identity validation report |
| OA-11 | Branch governance and CODEOWNERS are active | Repository governance evidence |
| OA-12 | Required CI/CD checks are operational | Required-check validation report |
| OA-13 | Security controls are configured as applicable | Security configuration evidence |
| OA-14 | Project validation is completed | Project validation report |
| OA-15 | Negative validation demonstrates mandatory controls | Negative test evidence |
| OA-16 | Project onboarding report is complete | Onboarding report |
| OA-17 | Human Owner acceptance is recorded | Acceptance record |
| OA-18 | Project handover is completed | Handover record |

### 09.12.3 Critical Onboarding Conditions

The following conditions are mandatory:

1. The project has an independent repository.
2. The project uses an accepted FCP version.
3. The FCP version and hashes are pinned.
4. Factory-owned configuration remains unchanged outside the approved update process.
5. Project-specific additions cannot weaken mandatory factory controls.
6. The required identity separation is preserved.
7. Independent QA separation is enforceable.
8. Mandatory Quality Gates remain applicable.
9. Required GitHub checks are active and cannot be silently skipped.
10. Security applicability is governed and traceable.
11. Human approval boundaries remain intact.
12. Project validation evidence is complete and traceable.
13. Human Owner acceptance is recorded before the project is declared fully onboarded.
14. The factory readiness status permits onboarding (09.1.6).
15. All seven required checks are required in R-MAIN with GitHub Actions as expected source.
16. Agent identities were installed only after repository protections were active (09.5.6).
17. The pilot task (PV-26) completed with Independent QA evidence published by ID-QA.

Failure of any critical condition blocks onboarding acceptance.

### 09.12.4 Cross-Document Consistency

| ID | Requirement |
|---|---|
| CC-01 | Project architecture follows LAB-01 |
| CC-02 | Project governance preserves LAB-02 |
| CC-03 | Agent roles and authority preserve LAB-03 |
| CC-04 | Project engineering follows LAB-04 |
| CC-05 | Quality Gate applicability preserves LAB-05 |
| CC-06 | FCP adoption and project configuration preserve LAB-06 |
| CC-07 | GitHub and CI/CD setup follows LAB-07 |
| CC-08 | The factory baseline adopted by the project is consistent with LAB-08 acceptance |
| CC-09 | Factory–Project repository independence is maintained |
| CC-10 | D1–D5 binding decisions remain preserved |
| CC-11 | The nine logical engineering roles remain intact |
| CC-12 | Human approval boundaries remain explicit |
| CC-13 | Independent QA remains isolated from development |
| CC-14 | Project-specific configuration does not weaken factory controls |
| CC-15 | Evidence and audit records remain traceable |
| CC-16 | Project onboarding does not redefine factory-level policies |

### 09.12.5 Acceptance Authority

The Human Owner retains final acceptance authority for the onboarding baseline as defined by the applicable governance framework.

The onboarding decision must be one of:

- ACCEPTED
- ACCEPTED WITH OBSERVATIONS
- REQUIRES REVISION
- REJECTED

The decision must be recorded with supporting validation evidence.

### 09.12.6 Final Acceptance Statement

LAB-09 is complete when:

1. A standardized project intake process is established.
2. Project qualification and baseline definition are documented.
3. Repository initialization is repeatable.
4. FCP adoption is controlled and verifiable.
5. Project-specific configuration is governed.
6. GitHub and CI/CD controls are configured.
7. Project validation is complete.
8. Mandatory controls and negative tests pass.
9. The onboarding report and evidence package are complete.
10. Human Owner acceptance is recorded.
11. The project handover is complete.
12. The project is ready to enter the standard engineering lifecycle.

## 09.13 – PROJECT ONBOARDING KIT

LAB-09 is implemented by the **Project Onboarding Kit**, maintained in the factory repository and released together with the FCP. The Kit contains only onboarding vehicles; it contains no factory-owned configuration (09.1.7).

| Kit component | Purpose | Used in |
|---|---|---|
| Project template | Project-owned skeleton (09.1.7) | B3 |
| Intake record and qualification templates | 09.3 | O1, O2 |
| Project Charter and technical baseline templates | 09.4 | O3 |
| Classification-to-configuration worksheet | Derives minimum applicability and controls (09.3.3) | O3, O6 |
| `factory-sync` commands: `bootstrap`, `adopt`, `upgrade`, `verify`, `render-settings` | Distribution and integrity (09.5.6, 09.6, 09.6.7) | O4, O5, maintenance |
| Ruleset and environment definitions | R-MAIN, R-SRC, R-EVID, R-TAG, environments (LAB-07) | B4, B6 |
| Onboarding checklist with bootstrap log | Records B1–B8 and O1–O10 | O4–O9 |
| Project validation checklist and harness profile | PV-01–PV-27 and the project negative set | O8 |
| Onboarding report template | 09.9.6 | O9 |

### 09.13.1 Revision Record

| Version | Date | Summary |
|---|---|---|
| 1.0 | 19 Dec 2026 | Initial baseline. |
| 1.1 | 21 Dec 2026 | ADR-0004 (lifecycle document pull requests): Project Charter through a document pull request (09.4.5) |

**END OF LAB-09**

QuantumSky_Lab – Engineering Software with Discipline, Evidence, and Human Oversight.