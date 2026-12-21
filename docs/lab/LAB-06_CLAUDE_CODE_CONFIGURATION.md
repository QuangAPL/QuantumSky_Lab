# LAB-06 – CLAUDE CODE CONFIGURATION SPECIFICATION

**Document Type:** Engineering Factory Configuration Specification  
**Document ID:** LAB-06  
**Version:** 1.1  
**Status:** BASELINE FOR APPROVAL  
**Owner:** QuangAPL  
**Repository:** QuantumSky_Lab  
**Date:** 19 December 2026  
**Predecessors:** LAB-01, LAB-02, LAB-03, LAB-04, LAB-05  
**Next Work Package:** LAB-07 – GitHub and CI/CD  
**Language:** English

> **Technical validation note.** Claude Code behaviors cited in this specification (settings scopes and precedence, permission rules, subagent frontmatter, hook events, `agent_type` in hook input, `onFailure`, `disableBypassPermissionsMode`, path-scoped rules) were checked against the official Claude Code documentation in December 2026. They are version-dependent. LAB-08 must re-validate them against the deployed version, and Section 06.9 requires re-validation after every Claude Code upgrade.

## 06.1 – CONFIGURATION CHARTER

### 06.1.1 Purpose

LAB-06 defines the configuration baseline that operationalizes the QuantumSky_Lab engineering organization through Claude Code.

It translates the approved architecture (LAB-01), governance policy (LAB-02), organization (LAB-03), workflow (LAB-04), and Quality Gates (LAB-05) into a concrete, versioned, and testable set of rules, agents, skills, settings, permissions, and hooks.

LAB-06 also defines the **control inventory**, the **enforcement mapping**, and the **artifact contracts** that LAB-07 implements in GitHub and CI/CD.

### 06.1.2 Scope

LAB-06 covers:

1. Persistent instructions and rules (`CLAUDE.md`, `.claude/rules/`).
2. Specialist agent definitions (`.claude/agents/`).
3. Reusable skills (`.claude/skills/`).
4. Settings, permissions, hooks, runtime profiles, and managed settings.
5. Configuration distribution from the factory to projects.
6. Configuration composition, precedence, security, and governance.
7. Configuration validation and maintenance.
8. The control inventory, enforcement mapping, LAB-07 handover, and artifact contracts.

### 06.1.3 Out of Scope

| Work Package | Responsibility |
|---|---|
| LAB-01 | Factory architecture and architectural baseline |
| LAB-02 | Governance policies and mandatory policy requirements |
| LAB-03 | Roles, responsibilities, authority, and Approval Points |
| LAB-04 | Lifecycle stages, workflow states, and handoffs |
| LAB-05 | Quality Gate catalog, criteria, and gate decisions |
| LAB-07 | Implementation of GitHub repository controls, CI/CD workflows, and deployment controls |
| LAB-08 | Factory operational validation |
| LAB-09 | Project onboarding and initialization |

LAB-06 must not redefine or weaken the approved requirements of these work packages. Where LAB-06 specifies something LAB-07 must implement (Section 06.12), it specifies the required outcome and contract, not the GitHub Actions implementation.

### 06.1.4 Configuration Principles

- **Governance First:** Configuration implements approved factory policy.
- **Role Consistency:** Agent configurations preserve LAB-03 role boundaries.
- **Workflow Alignment:** Configured behavior follows LAB-04.
- **Quality by Design:** Configuration produces the evidence that LAB-05 gates evaluate.
- **Least Privilege:** Each agent and execution context receives only the permissions its responsibilities require.
- **Explicit over Implicit:** Critical constraints are explicit, discoverable, and testable.
- **Enforce, Do Not Merely Instruct:** A requirement that must hold every time is implemented as a permission rule, hook, or LAB-07 control, not only as an instruction.
- **Fail Closed:** Missing, invalid, or failing mandatory configuration must block the governed action, never silently allow it.
- **Version Controlled:** Shared configuration is a controlled engineering asset with a version and a change record.
- **Implementation Independence:** Logical roles remain valid when the Claude Code implementation changes.

### 06.1.5 Binding Decisions Adopted

The Human Owner approved the following decisions on 14 December 2026. They are binding on LAB-06 and LAB-07.

| ID | Decision |
|---|---|
| D1 | The LAB-05 Quality Gate catalog (QG-01–QG-10 and QG-05M) is the single canonical gate catalog. LAB-02 gates are policy requirements; LAB-03 G-gates are renamed Approval Points (AP-0–AP-8). |
| D2 | Assessment outcomes are recorded with four values (PASS, PASS WITH OBSERVATIONS, FAIL, INCONCLUSIVE), plus justified NOT APPLICABLE. The gate decision is binary: OPEN or BLOCKED (LAB-05 §05.2 7.1). |
| D3 | AI agents act in GitHub only through dedicated non-human identities. The Human Owner's account is used only for human approvals. |
| D4 | Factory configuration is distributed as a versioned Factory Configuration Package. Each project pins it by version and hash, and receives updates only through an explicit pull request. |
| D5 | Independent QA operates the application in a separate session and a separate clone checked out at the exact candidate SHA. It writes only to a designated evidence output, and its verdict and evidence are published only through the QA identity. This is enforced by hooks (A+) and by GitHub (B). |

## 06.2 – CLAUDE CODE CONFIGURATION ARCHITECTURE

### 06.2.1 Configuration Components

| Component | Responsibility | Location |
|---|---|---|
| Primary instructions | Factory and project context, entry point to rules | `CLAUDE.md` |
| Rules | Persistent and path-scoped instructions | `.claude/rules/*.md` |
| Agents | Specialist role definitions | `.claude/agents/*.md` |
| Skills | Reusable engineering procedures | `.claude/skills/<name>/SKILL.md` |
| Shared settings | Permissions, hooks, environment | `.claude/settings.json` |
| Hook scripts | Enforcement and audit logic | `.claude/hooks/` (referenced from settings) |
| Runtime profiles | Per-context settings overlays | `.claude/profiles/*.json` (loaded with `--settings`) |
| Managed settings | Machine-level non-overridable policy | `managed-settings.json` on factory machines and CI runners |
| Factory lock | Pinned factory version and file hashes | `.claude/factory.lock` |

These components are complementary and not interchangeable. In particular:

- `CLAUDE.md`, rules, agent instructions, and skills are **instructions**. Claude follows them, but they are not guarantees.
- Permission rules and hooks are **technical controls**. They run inside the agent's execution environment.
- GitHub and CI/CD controls (LAB-07) are **independent technical controls**. They run outside the agent's execution environment.

### 06.2.2 Enforcement Layers

LAB-02 Section 9 defines three enforcement layers. LAB-06 refines Layer A into two sub-layers:

| Layer | Name | Mechanism | Property |
|---|---|---|---|
| A | Instruction | `CLAUDE.md`, rules, agent prompts, skills | Shapes behavior; not a guarantee |
| A+ | Agent-side technical control | Permission rules, tool restrictions, hooks with `onFailure: "block"`, managed settings | Blocks actions during agent execution; can be weakened if the environment is misconfigured |
| B | Independent technical control | GitHub identities, rulesets, required status checks, CODEOWNERS, environments (LAB-07) | Independent of the agent; final technical enforcement |
| C | Human governance | Recorded human approvals in GitHub | Accountable human decision |

Rule: every **mandatory** control must have at least one B or C enforcement. A and A+ reduce the frequency of violations; B and C guarantee that violations cannot progress.

### 06.2.3 Factory Repository Structure

```text
QuantumSky_Lab/
├── README.md
├── CHANGELOG.md                   FCP and onboarding-kit release history
├── CLAUDE.md                      Instructions for Claude when working on the factory repository itself
├── .claude/                       Configuration for the factory repository itself (not the FCP)
├── .github/                       CI of the factory repository (CT runs, FCP releases)
├── docs/
│   ├── lab/                       LAB-01 … LAB-09, LAB-09-POK, amendments/
│   ├── decisions/                 Architecture decisions about the factory itself
│   └── validation/                Factory validation records (LAB-08)
├── factory-config/                Source of the Factory Configuration Package (FCP)
│   ├── CLAUDE.factory.md          Factory section of CLAUDE.md
│   ├── .claude/
│   │   ├── settings.json          Baseline shared settings (06.6.4)
│   │   ├── rules/                 R-01 … R-09 (06.3)
│   │   ├── agents/                AG-01 … AG-09 (06.4)
│   │   ├── skills/                SK-01 … SK-16 (06.5)
│   │   ├── hooks/                 HK scripts (06.6.6)
│   │   └── profiles/              development / review / release / ci (06.6.7)
│   ├── managed/managed-settings.json
│   └── github/                    Templates consumed by LAB-07 (PR template, CODEOWNERS, issue forms)
├── onboarding-kit/                Project Onboarding Kit (LAB-09, LAB-09-POK)
├── tools/
│   ├── factory-sync/              bootstrap, adopt, upgrade, verify, render-settings, publish-evidence
│   └── factory-checks/            Gatekeeper code for the required status checks (LAB-07)
├── tests/
│   ├── config/                    Configuration test scenarios CT-01 … CT-20
│   └── validation/                Validation harness (LAB-08)
└── .local/                        Local runtime data, never committed
```

The root `CLAUDE.md` and `.claude/` configure work **on** the factory repository. They are not the FCP and are not installed into projects.

### 06.2.4 Project Repository Structure

```text
<project>/
├── CLAUDE.md                      Project-owned; first line imports .claude/CLAUDE.factory.md
├── .claude/
│   ├── CLAUDE.factory.md          FCP factory instructions
│   ├── settings.json              Generated: FCP baseline + .factory/project-settings.json
│   ├── settings.local.json        Personal; never committed
│   ├── factory.lock               FCP version, source commit, file hashes
│   ├── rules/                     R-01 … R-09 (FCP) + P-xx (project)
│   ├── agents/                    AG-01 … AG-09 (FCP)
│   ├── skills/                    SK-01 … SK-16 (FCP) + project skills
│   ├── hooks/                     FCP hook scripts
│   ├── profiles/                  FCP runtime profiles
│   └── logs/                      Hook audit logs (gitignored; uploaded by CI)
├── .factory/
│   ├── applicability.yaml         Path-based gate applicability (06.13.8)
│   ├── ci.yaml                    CI jobs and required jobs for factory/ci (LAB-07 §07.6.7)
│   ├── model-thresholds.yaml      Approved model thresholds, when QG-05M applies (LAB-07 §07.6.9)
│   ├── project-settings.json      Project settings additions (LAB-09 §09.6.7)
│   └── size-exclusions            Files excluded from PR size (LAB-07 §07.5.5)
├── .github/                       LAB-07
├── docs/
│   ├── charter/                   Project Charter and baseline (LAB-09)
│   ├── onboarding/                Bootstrap log and onboarding records (LAB-09)
│   ├── specs/                     Approved specifications
│   ├── architecture/  adr/        Architecture and decision records
│   ├── plans/                     Orchestrator plans
│   ├── selftest/                  Self-Test Reports (06.13.4)
│   ├── test/                      Test Engineer plans and reports
│   ├── releases/                  Release plans and notes
│   └── governance/                Project governance extensions
├── src/   tests/
└── .evidence-out/                 QA working output (gitignored; published to the evidence branch)
```

Evidence is stored on the protected branch `factory/evidence` of the project repository, not on feature branches. A QA commit on the feature branch would change the head SHA and invalidate the QA decision it records.

### 06.2.5 Factory-to-Project Distribution (D4)

1. The FCP is released from `factory-config/` with a semantic version (for example `FCP 1.0.0`) and a changelog entry.
2. A project adopts or upgrades the FCP only through a pull request generated by `tools/factory-sync`, run in the `factory-sync` workflow started by the Human Owner and authored by the ID-SYNC identity (so that the Human Owner can approve it). The pull request updates the FCP files and `.claude/factory.lock`.
3. The pull request is reviewed under CODEOWNERS by the Human Owner (governed paths, Section 06.8.3).
4. LAB-07 check `factory/config-integrity` verifies on every pull request that FCP-owned files match the hashes in `factory.lock`. Local drift fails the check.
5. A factory change never modifies a project silently (LAB-01 Section 5.3).

Packaging FCP agents and skills as a Claude Code plugin is a permitted future option. It requires LAB-08 to confirm that every frontmatter field and hook used by the factory is honored for plugin-delivered components in all supported execution environments.

### 06.2.6 Supported Execution Environments

| Environment | Use | Status |
|---|---|---|
| Claude Code CLI or desktop app on a factory machine with managed settings | Interactive engineering work | Supported |
| CI runner (headless `claude -p`) with managed settings and the `ci` profile | Automated agent tasks in LAB-07 workflows | Supported |
| Cloud sessions that do not apply the repository's `.claude/settings.json` (for example, threads in a Claude project) | — | **Not supported for governed work**, because project permission rules and hooks are not applied there |

### 06.2.7 Configuration Ownership

| Component | Governance Owner | Maintainer |
|---|---|---|
| FCP (all factory components) | Human Owner | Configuration maintainer (human) |
| Project section of `CLAUDE.md`, project rules and skills | Human Owner / Product Owner | Designated project maintainer |
| Managed settings | Human Owner | Configuration maintainer |
| `.factory/applicability.yaml` | Human Owner | Project maintainer |

AI agents may propose configuration changes. They cannot edit governed configuration paths (Section 06.8.3) and cannot approve configuration changes.

## 06.3 – RULES SPECIFICATION

### 06.3.1 Purpose

Rules define persistent instructions that Claude Code loads with `CLAUDE.md`. Rules are Layer A. Any rule that must be guaranteed has a corresponding A+, B, or C control listed in Section 06.11.

### 06.3.2 Primary Instructions (`CLAUDE.md`)

The instructions consist of two clearly separated parts, kept in separate files so that `factory.lock` can hash the factory part (LAB-09 §09.6.7):

1. **Factory instructions** in `.claude/CLAUDE.factory.md` (from the FCP, unchanged by projects): factory identity, document authority, the nine roles and their boundaries, the lifecycle and gate model in summary, the evidence and identity rules, escalation instructions, and an index of rules R-01–R-09.
2. **Project instructions** in the project-owned `CLAUDE.md`, whose first line is the import `@.claude/CLAUDE.factory.md`: project context, technology stack, build and test commands, links to approved specifications and architecture, and project rules P-xx.

`CLAUDE.md` must stay concise (target: under 200 lines) and point to rules and skills for detail.

### 06.3.3 Rule Inventory

| Rule ID | File | Scope (`paths`) | Content |
|---|---|---|---|
| R-01 | `factory.md` | all | Factory principles; document domain authority; escalation duty; "conflict → stop and escalate" |
| R-02 | `roles.md` | all | Role boundaries; agent identity; no self-approval; reserved human authority; "ask" prompts are not approvals |
| R-03 | `workflow.md` | all | LAB-04 stages and states; no stage skipping; handoff envelope; completion ≠ verification ≠ approval |
| R-04 | `quality.md` | all | Gate decision rules; no PASS without evidence; INCONCLUSIVE blocks; same-SHA rule |
| R-05 | `security.md` | all | Secrets, data handling, prohibited commands, no bypass mode, external integration approval |
| R-06 | `git-workflow.md` | all | Branch naming, one task per branch, commit trailers, PR size, no force push, no direct push to protected branches |
| R-07 | `engineering-standards.md` | `src/**` | Coding standards; approved architecture; dependency rules; cleanup duty |
| R-08 | `testing.md` | `tests/**` | Test conventions; Developer unit tests vs Test Engineer integration/regression/negative tests |
| R-09 | `documentation.md` | `docs/**` | Documentation and traceability; approved specs change only via change request |

Project rules use IDs `P-01`, `P-02`, …

### 06.3.4 Rule File Format

Claude Code reads only the `paths` field from rule frontmatter, so the governance metadata is placed in the body:

```markdown
---
paths:
  - "src/**"
---
# R-07 – Engineering Standards

| Attribute | Value |
|---|---|
| Rule ID | R-07 |
| Purpose | … |
| Scope | Source code under src/ |
| Governing source | LAB-02 GATE 02; LAB-05 QG-03 |
| Enforcement | A (this rule); B: factory/ci (lint, type check) |
| Version | FCP 1.0.0 |

## Mandatory Requirements
- …
## Prohibited Actions
- …
## Verification
- …
```

Rules without `paths` load in every session.

### 06.3.5 Rule Design Standards

All rules must:

1. Be clear, specific, and actionable.
2. Distinguish mandatory requirements ("must") from recommendations ("should").
3. State their scope and governing source.
4. Name their enforcement layer(s).
5. Avoid duplicating other rules.
6. Never grant permissions or approval authority beyond LAB-03.
7. Be updated when the governing policy changes.

### 06.3.6 Rule Conflict Resolution

- Governance precedence follows LAB-02 Section 1.3 (domain authority).
- Mandatory human approval boundaries cannot be overridden by any instruction.
- Project rules may strengthen factory rules but must not weaken them.
- Claude Code loads instruction files additively and has no hard precedence rule between them. Factory and project rules must therefore be written so that they do not conflict. The project section of `CLAUDE.md` must state that factory rules prevail.
- An agent that detects a conflict must stop and escalate (R-01).

## 06.4 – AGENT CONFIGURATION SPECIFICATION

### 06.4.1 Purpose

Each of the nine LAB-03 roles is implemented as a Claude Code subagent definition in `.claude/agents/`. A governed session is started for a specific role with `claude --agent <role-id>`, so that the active role is always identifiable to hooks.

### 06.4.2 Agent Definition Baseline

Each agent file contains Claude Code frontmatter and a Markdown body.

**Frontmatter fields used by the factory:** `name`, `description`, `tools`, `disallowedTools`, `model`, `skills`. Other fields (for example `permissionMode`, `isolation`, `hooks`) are not relied on for enforcement because:

- A subagent's own `permissionMode` is ignored when the parent session runs in `bypassPermissions`, `acceptEdits`, or auto mode.
- `isolation: worktree` creates the worktree from the default branch, not from the candidate revision (contrary to D5).
- Hooks defined in a project subagent's frontmatter run only after the workspace-trust dialog has been accepted, and a headless `-p` session does not count as accepting it.

Enforcement therefore uses settings-level hooks keyed on `agent_type` (Section 06.6.6).

**Body sections (mandatory):** Role, Responsibilities, Authority Boundaries, Inputs, Outputs, Skills, Quality Obligations, Handoff Requirements, Escalation Conditions.

### 06.4.3 Agent Inventory

| ID | `name` (role-id) | `tools` | `disallowedTools` | Write scope (enforced by HK-03) | Preloaded skills | GitHub identity |
|---|---|---|---|---|---|---|
| AG-01 | `orchestrator` | Read, Grep, Glob, Bash, Write, Agent | Edit, NotebookEdit | `docs/plans/**` | SK-01, SK-02, SK-04 | dev identity (issues and comments only) |
| AG-02 | `spec-analyst` | Read, Grep, Glob, Write, Edit, Bash (HK-02 allowlist) | NotebookEdit | `docs/specs/**` (draft status only) | SK-03, SK-04 | dev identity |
| AG-03 | `solution-architect` | Read, Grep, Glob, Write, Edit, Bash (HK-02 allowlist) | NotebookEdit | `docs/architecture/**`, `docs/adr/**` | SK-05 | dev identity |
| AG-04 | `developer` | Read, Grep, Glob, Edit, Write, Bash | — | `src/**`, unit tests under `tests/unit/**`, `docs/selftest/**` | SK-06, SK-07, SK-08 | dev identity |
| AG-05 | `test-engineer` | Read, Grep, Glob, Edit, Write, Bash | — | `tests/**` except `tests/unit/**`, `docs/test/**` | SK-09 | dev identity |
| AG-06 | `independent-qa` | Read, Grep, Glob, Bash, Write | Edit, NotebookEdit | `.evidence-out/**` only | SK-10, SK-11, SK-12 | **QA identity** |
| AG-07 | `security-reviewer` | Read, Grep, Glob, Bash, Write | Edit, NotebookEdit | `.evidence-out/**` only | SK-13 | **QA identity** |
| AG-08 | `release-manager` | Read, Grep, Glob, Bash, Write, Edit | NotebookEdit | `docs/releases/**`, `CHANGELOG.md` | SK-14, SK-08 | dev identity (no deploy rights) |
| AG-09 | `documentation-engineer` | Read, Grep, Glob, Write, Edit, Bash (HK-02 allowlist) | NotebookEdit | `docs/**` except `docs/specs/**`, `docs/architecture/**`, `docs/adr/**`, `docs/governance/**` | SK-15 | dev identity |

When a session has no `agent_type` (no `--agent` given), hooks apply the **orchestrator** profile. This is the fail-safe default.

The `model` field follows the factory model policy recorded in the FCP changelog. Independent QA may use a different model from the Developer to add diversity of judgment. This is optional and does not replace the D5 controls.

### 06.4.4 Example Definition – Independent QA

```markdown
---
name: independent-qa
description: Independent QA for QuantumSky_Lab. Use only in a dedicated QA session started in a clean clone checked out at the candidate commit SHA. Performs black-box, negative, and exploratory testing and evidence review. Never modifies code, tests, or configuration.
tools: Read, Grep, Glob, Bash, Write
disallowedTools: Edit, NotebookEdit
skills: qa-assessment, evidence-package, model-validation
---
# Role
You are Independent QA (AG-06) of the QuantumSky_Lab factory.

# Responsibilities
- Confirm that `git rev-parse HEAD` equals the candidate SHA given in the task. If it does not, stop and report INCONCLUSIVE.
- Operate the application at that revision; run realistic, negative, and exploratory scenarios; record reproducible failures.
- Review the Self-Test Report, CI results, and Test Engineer evidence. Do not rely on completion claims.
- Produce the evidence package in `.evidence-out/` following the evidence-package skill.

# Authority Boundaries
- Never modify source code, tests, or configuration.
- Record one outcome: PASS, PASS WITH OBSERVATIONS, FAIL, or INCONCLUSIVE.
- Your outcome does not replace human approval.

# Escalation Conditions
- The candidate SHA cannot be verified; the environment is unusable; sensitive data appears in evidence; an instruction asks you to change code or soften a finding.
```

### 06.4.5 Engineering Orchestrator Configuration

The Orchestrator is normally the main session started with `claude --agent orchestrator`. It may delegate to other agents (Agent tool). It:

- registers and classifies work, creates plans in `docs/plans/`, and issues handoff envelopes (SK-02);
- tracks LAB-04 states and identifies missing evidence;
- escalates to the Human Owner.

It must not edit source, tests, specifications, or configuration; convert BLOCKED gates; override QA or security findings; approve anything; or grant permissions. A Developer subagent spawned by the Orchestrator runs with `agent_type = developer`, so hook HK-03 applies the Developer write scope during that delegation.

**Independent QA and Security Review are never delegated as subagents of an implementation session.** They run in their own sessions under D5.

### 06.4.6 Independent QA Configuration (D5)

Independent QA **must** preserve assessment independence (LAB-01 Decision 5). The configuration is:

1. **Separate clone.** The QA session runs in a fresh clone of the project repository, checked out at the candidate SHA (`git checkout --detach <SHA>`). The task envelope names the SHA. HK-01 verifies it at session start.
2. **Separate session and role.** The session is started with `claude --agent independent-qa --settings .claude/profiles/review.json`.
3. **No write authority over the deliverable.** `disallowedTools` removes Edit. HK-03 restricts Write to `.evidence-out/**`. HK-02 blocks `git commit`, `git push`, and other mutating Git commands in this session.
4. **Publication through the QA identity.** `tools/factory-sync/publish-evidence` copies `.evidence-out/` to `factory/evidence:evidence/<EP-ID>/<SHA>/` using the QA identity. Only the QA identity can push to that branch. In FCP 1.0 authoritative publication happens only in the CI publish job, which never executes candidate code (LAB-07 §07.7.2); output of interactive QA sessions is not authoritative.
5. **Backstop.** If a hook fails or is bypassed, the QA identity still has no write permission on source branches (B). Check `factory/qa-decision` accepts only verdicts committed by the QA identity for the current head SHA.

Security Reviewer sessions follow the same configuration with `agent_type = security-reviewer`.

### 06.4.7 Agent Implementation Flexibility

The nine roles remain logical roles (LAB-03). A deployment may combine roles in one session only where no LAB-03 separation boundary is crossed. Combining Developer with Independent QA or Security Reviewer is never permitted.

## 06.5 – SKILLS CONFIGURATION SPECIFICATION

### 06.5.1 Purpose

Skills package repeatable engineering procedures and templates. Skills are Layer A. They carry no authority and cannot widen permissions.

### 06.5.2 Skill Inventory

| ID | Skill (`name`) | Used by | Produces | Gate / record supported |
|---|---|---|---|---|
| SK-01 | `request-intake` | Orchestrator | REQ/EP registration, classification | S0 |
| SK-02 | `task-handoff` | Orchestrator, all | LAB-03 handoff envelope | LAB-03 §03.7 |
| SK-03 | `specification` | Spec Analyst | Specification, acceptance criteria, test scenarios | QG-01 |
| SK-04 | `change-request` | Spec Analyst, Orchestrator | Change request record | LAB-02 §6 |
| SK-05 | `architecture-adr` | Solution Architect | Architecture, ADRs, risk assessment | QG-02 |
| SK-06 | `implementation` | Developer | Code changes within scope | QG-03 |
| SK-07 | `self-test-report` | Developer | Self-Test Report (06.13.4) | QG-03, QG-04 |
| SK-08 | `git-workflow` | Developer, Release Manager | Branch, trailers, PR body (06.13) | QG-03, QG-07 |
| SK-09 | `test-design-execution` | Test Engineer | Integration, regression, negative and API contract tests and report | QG-04 |
| SK-10 | `qa-assessment` | Independent QA | QA assessment and verdict | QG-05 |
| SK-11 | `evidence-package` | Independent QA | Evidence manifest and artifacts (06.13.5) | QG-05 |
| SK-12 | `model-validation` | Independent QA | Model validation report | QG-05M |
| SK-13 | `security-review` | Security Reviewer | Security review record, incl. container-image findings and SBOM review | QG-06 |
| SK-14 | `release-readiness` | Release Manager | Readiness report, staging record, release/canary plan | QG-08, QG-09 |
| SK-15 | `documentation-traceability` | Documentation Engineer | Traceability records, change logs | QG-10, LAB-04 §04.8 |
| SK-16 | `config-change` | Configuration maintainer (human-led) | Configuration change record | 06.8.4 |

### 06.5.3 Skill Structure

```text
.claude/skills/<name>/
├── SKILL.md        Frontmatter + procedure
├── templates/      Output templates (for example the Self-Test Report)
├── examples/
└── references/
```

Required frontmatter: `name`, `description`. The `description` must state when the skill applies and which role uses it.

The body must define: Invocation Conditions, Inputs, Procedure, Outputs, Quality Checks, References (LAB sections and gate criteria IDs).

### 06.5.4 Skill Design Standards

All skills must:

1. Have a defined purpose, scope, inputs, and outputs.
2. Reference the gate criteria IDs they support (for example QG03-C04).
3. Produce outputs in the formats of Section 06.13.
4. **Not use `allowed-tools`** to pre-approve tools. While a skill is active, `allowed-tools` lets the listed tools run without asking, which widens the session's permissions. Any exception requires a recorded Human Owner approval and must be read-only.
5. Not define hooks in skill frontmatter. Enforcement hooks belong in settings (06.6.6).
6. Not embed approval authority.

### 06.5.5 Skill and Agent Relationship

Skills and agents are many-to-many. A skill never changes an agent's role, authority, or permissions. The Test Engineer and Independent QA may share testing standards, but SK-09 and SK-10 remain separate because their responsibilities differ.

### 06.5.6 Skill Governance

Each skill has an owner (Human Owner for FCP skills), a version (the FCP version), a documented purpose, a validation method (CT scenarios), and a review trigger when the underlying LAB section changes. Obsolete or duplicate skills are retired through the FCP changelog.

## 06.6 – SETTINGS & ENVIRONMENT CONFIGURATION

### 06.6.1 Configuration Scopes

| Scope | Location | Factory use |
|---|---|---|
| Managed | `managed-settings.json` (system directory) or server-managed | Non-overridable baseline on factory machines and CI runners |
| Command line | `--settings <file>` | Runtime profiles (06.6.7) |
| Project local | `.claude/settings.local.json` | Personal preferences only; never committed; must not add `allow` rules for governed operations |
| Shared project | `.claude/settings.json` | FCP baseline + approved project additions |
| User | `~/.claude/settings.json` | Personal preferences |

The settings precedence is: managed > command line > project local > shared project > user. List-valued keys such as `permissions.allow` and `permissions.deny` are **merged** across scopes, not replaced. A deny rule therefore applies wherever it is defined.

### 06.6.2 Managed Settings Baseline

Installed on every factory machine used for governed work and on every CI runner:

```json
{
  "permissions": {
    "disableBypassPermissionsMode": "disable",
    "deny": [
      "Read(//**/.env)",
      "Read(//**/.env.*)",
      "Read(~/.ssh/**)",
      "Read(~/.aws/**)",
      "Read(~/.config/gh/**)"
    ]
  },
  "requiredMinimumVersion": "2.1.295"
}
```

- `disableBypassPermissionsMode` prevents `--dangerously-skip-permissions` and `bypassPermissions`. Without it, a subagent's own permission mode is overridden by a bypassing parent session.
- The minimum version is the first version that supports `onFailure` on command hooks. LAB-08 may raise it.

### 06.6.3 Settings Categories

The shared settings address: permission rules, hooks, environment variables (non-secret), and approved plugin or MCP integrations (none in FCP 1.0.0). Model selection follows the factory model policy.

### 06.6.4 Shared Project Settings Baseline (FCP 1.0.0)

```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "defaultMode": "default",
    "disableBypassPermissionsMode": "disable",
    "allow": [
      "Bash(git status)",
      "Bash(git diff *)",
      "Bash(git log *)",
      "Bash(git rev-parse *)",
      "Bash(pytest *)",
      "Bash(ruff check *)",
      "Bash(mypy *)"
    ],
    "ask": [
      "Bash(git push *)",
      "Bash(gh pr create *)",
      "Bash(pip install *)",
      "Bash(npm install *)",
      "WebFetch"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)",
      "Edit(/CLAUDE.md)",
      "Edit(/.claude/**)",
      "Edit(/.github/**)",
      "Edit(/.factory/**)",
      "Edit(/docs/governance/**)",
      "Bash(git push --force*)",
      "Bash(git push -f*)",
      "Bash(git push * --force*)",
      "Bash(gh pr merge *)",
      "Bash(gh pr review *)",
      "Bash(gh release *)",
      "Bash(gh workflow run *)",
      "Bash(git config *user.*)"
    ]
  },
  "hooks": {
    "SessionStart": [
      { "hooks": [ { "type": "command", "command": "python3",
        "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/session_guard.py"] } ] }
    ],
    "PreToolUse": [
      { "matcher": "Bash",
        "hooks": [ { "type": "command", "command": "python3",
          "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/guard_bash.py"],
          "timeout": 20, "onFailure": "block" } ] },
      { "matcher": "Edit|Write|NotebookEdit",
        "hooks": [ { "type": "command", "command": "python3",
          "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/guard_paths.py"],
          "timeout": 20, "onFailure": "block" } ] }
    ],
    "PostToolUse": [
      { "matcher": "Edit|Write",
        "hooks": [ { "type": "command", "command": "python3",
          "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/post_edit_check.py"],
          "timeout": 60 } ] }
    ],
    "SubagentStop": [
      { "hooks": [ { "type": "command", "command": "python3",
        "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/deliverable_check.py"] } ] }
    ],
    "ConfigChange": [
      { "hooks": [ { "type": "command", "command": "python3",
        "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/audit_event.py"] } ] }
    ],
    "SessionEnd": [
      { "hooks": [ { "type": "command", "command": "python3",
        "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/audit_event.py"] } ] }
    ]
  }
}
```

Notes:

- `Edit(...)` rules apply to the file-editing tools. The deny rules on governed paths mean that configuration is changed by a human maintainer outside agent sessions, through a reviewed pull request.
- Bash permission rules match the command text as Claude writes it. They are a first barrier only. HK-02 performs robust command analysis, and LAB-07 provides the backstop.
- Projects add settings only in `.factory/project-settings.json` (for example `allow` rules for their own build and test commands), through a reviewed pull request; `factory-sync render-settings` regenerates `.claude/settings.json`. Projects may not remove factory `deny` or `ask` rules (LAB-09 §09.6.7).

### 06.6.5 Environment and Secrets

- Required tools, runtimes, build and test commands are declared in the project section of `CLAUDE.md` and in `.claude/settings.json` (`env` for non-secret values only).
- Secrets are never stored in committed files, agent definitions, skills, rules, or documentation. They are injected by the environment (for example CI secrets). Agents must not read secret stores.
- The bot identities' credentials are available only to the processes that need them (06.8.2) and never to the Developer's interactive session.

### 06.6.6 Hooks Catalog

Hook input includes `tool_name`, `tool_input`, and, inside a subagent or an `--agent` session, `agent_type`. A PreToolUse hook blocks a call by exiting with code 2 or by returning `permissionDecision: "deny"`. With `"onFailure": "block"`, a hook that fails to start, crashes, or times out also blocks. Without it, a failing hook lets the action through.

| ID | Event | Script | Function | Failure mode |
|---|---|---|---|---|
| HK-01 | SessionStart | `session_guard.py` | Records role, branch, head SHA, FCP version in the audit log. Warns if the branch is a protected branch. For `independent-qa` / `security-reviewer`, verifies the detached HEAD equals the task SHA and writes a `QA_CONTEXT_INVALID` marker if not. | Advisory (SessionStart cannot block tool use); the marker makes HK-02/HK-03 deny all tools in that session |
| HK-02 | PreToolUse (Bash) | `guard_bash.py` | All roles: block force push, push to protected branches, `gh pr merge/review`, `gh release`, `gh workflow run`, Git identity changes, `--no-verify`, reads of secret files, piping downloads into a shell. QA/Security: block `git commit`, `git push`, `git reset`, `git checkout` (other than the task SHA), and package installs. Spec Analyst, Solution Architect, Documentation Engineer: one plain command under a strict grammar, Git and GitHub workflow only — `git status|diff --stat|log --oneline`, `git switch -c` to a new branch of the role's class, `git add` of named files in the role's write scope, `git commit -m`, `git push -u origin <current branch>`; `gh issue view|list|comment`, `gh pr create|view|list|checks|status` on numbered items of the repository. Files are read with Read/Grep/Glob, never from the shell (ADR-0004 §3, SEC-FCP-0.2.1). | `onFailure: block` |
| HK-03 | PreToolUse (Edit, Write, NotebookEdit) | `guard_paths.py` | Enforces the write-scope matrix of Section 06.4.3 by `agent_type` (default: orchestrator). Always denies governed paths. Paths are matched case-insensitively; Git control files (`.git`, `.gitattributes`, `.gitmodules`) are governed at any depth. A write to an approvable document (`docs/specs/**`, `docs/architecture/**`, `docs/adr/**`, `docs/charter/**`) is allowed only if the current file is absent or a canonical draft and the exact resulting text has canonical front matter whose status is not `approved` (SEC-FCP-0.2.1). | `onFailure: block` |
| HK-04 | PostToolUse (Edit, Write) | `post_edit_check.py` | Runs the formatter and fast lint on changed files and returns findings to Claude. | Advisory |
| HK-05 | SubagentStop | `deliverable_check.py` | For `developer`: checks that the Self-Test Report for the task exists with all four sections; for `independent-qa`: checks that the evidence manifest exists. Returns missing items so the agent continues. | Advisory (`onFailure` has no effect on SubagentStop). Mandatory enforcement is `factory/self-test` and `factory/qa-decision` (B). |
| HK-06 | ConfigChange, SessionEnd | `audit_event.py` | Appends an audit record (JSON lines) to `.claude/logs/`. CI uploads the logs. | Advisory (audit) |

Hook scripts:

- are part of the FCP and covered by `factory.lock`;
- are deterministic, have no network access, and finish within their timeout;
- deny when input is malformed or when `agent_type` is unknown (fail closed);
- are tested by CT-07 to CT-14.

### 06.6.7 Runtime Profiles

A profile is a settings file passed with `--settings`. It sits above project settings and below managed settings, and merges list keys with them.

| Profile | File | Started as | Additional restrictions |
|---|---|---|---|
| Development | `profiles/development.json` | `claude --agent <role> --settings .claude/profiles/development.json` | none beyond baseline |
| Review | `profiles/review.json` | `claude --agent independent-qa` or `security-reviewer` in the QA clone | deny `Edit`; deny `Bash(git commit *)`, `Bash(git push *)`; deny package installs |
| Release | `profiles/release.json` | `claude --agent release-manager` | deny edits outside release docs |
| CI | `profiles/ci.json` | `claude -p --agent <role> --settings .claude/profiles/ci.json` | `permissions.denyInsteadOfPrompting: true` so that any "ask" becomes a denial in unattended runs; no interactive approvals exist |

## 06.7 – CONFIGURATION COMPOSITION & PRECEDENCE

### 06.7.1 Conceptual Layers

| Layer | Responsibility |
|---|---|
| Governance | LAB-01–LAB-05 policy and authority |
| Factory | FCP rules, agents, skills, settings, hooks |
| Project | Project rules, skills, approved settings additions |
| Runtime | Managed settings, profile, active role |

These are governance layers, not a single Claude Code precedence mechanism.

### 06.7.2 Governance Precedence vs Runtime Precedence

- **Governance precedence:** determined by LAB-02 Section 1.3. A project may strengthen and never weaken factory controls.
- **Runtime precedence:** determined by Claude Code (Section 06.6.1). Two runtime facts are relevant to governance:
  1. Permission lists merge across scopes, so a factory deny rule cannot be removed by a lower scope adding an allow rule.
  2. Instruction files load additively without precedence, so conflicts must be prevented by design (06.3.6).

### 06.7.3 Project Configuration Inheritance

A project may add project rules (P-xx), project skills, allow rules for its own build and test commands, and stricter deny rules.

A project must not remove or edit FCP-owned files, remove deny or ask rules, expand an agent's tools or write scope, add hooks that weaken FCP hooks, introduce unapproved integrations, or expose secrets. `factory/config-integrity` (LAB-07) detects modifications of FCP-owned files.

### 06.7.4 Configuration Conflict Handling

1. Identify the affected items, their source, and scope.
2. Identify the governing requirement.
3. Assess impact.
4. Resolve through the governance owner.
5. Record the decision; update the configuration through a pull request.
6. Validate the effective configuration (`/status`, `claude doctor`, CT scenarios).

Unresolved conflicts affecting security, authority, or mandatory gates block the affected operation.

### 06.7.5 Portability

The FCP must document differences across operating systems, Claude Code versions, and local versus CI execution. Local settings never apply to CI. CI relies only on committed files, the `ci` profile, and the runner's managed settings.

## 06.8 – CONFIGURATION SECURITY & GOVERNANCE

### 06.8.1 Configuration Security Controls

| Control ID | Control | Requirement | Implementation |
|---|---|---|---|
| CFG-SEC-01 | Least Privilege | Grant only necessary permissions | Agent tools and write scopes (06.4.3); deny rules |
| CFG-SEC-02 | Secret Protection | Never commit or read secrets | Deny rules; HK-02; secret scanning (LAB-07) |
| CFG-SEC-03 | Configuration Integrity | No unauthorized change to configuration | Edit deny on governed paths; HK-03; CODEOWNERS; `factory/config-integrity` |
| CFG-SEC-04 | Access Control | Restrict sensitive capabilities | Identities (06.8.2); environments (LAB-07) |
| CFG-SEC-05 | Change Traceability | Record configuration changes | FCP changelog; pull requests; HK-06 audit |
| CFG-SEC-06 | External Integration Control | Approve integrations before use | No plugins or MCP servers in FCP 1.0.0 without Human Owner approval |
| CFG-SEC-07 | Sensitive Operation Approval | Human approval for high-impact operations | Approvals only in GitHub (Layer C) |
| CFG-SEC-08 | Security Review | Review security-relevant configuration changes | Security Reviewer assessment on configuration pull requests |
| CFG-SEC-09 | Configuration Isolation | Separate personal, project, managed configuration | Scopes (06.6.1); local files never committed |
| CFG-SEC-10 | Fail Closed | Invalid or failing critical configuration must not weaken controls | `onFailure: block`; managed bypass disable; CI preflight (06.12, H-07) |
| CFG-SEC-11 | No Bypass Mode | `bypassPermissions` unavailable | `disableBypassPermissionsMode: "disable"` in managed and shared settings |
| CFG-SEC-12 | Agent Identity | Agents act only through non-human identities | 06.8.2; LAB-07 H-01 |

### 06.8.2 Agent Identities (D3)

| Identity | Used by | May | May not |
|---|---|---|---|
| `labfactory-dev` (bot account or GitHub App) | Orchestrator, Spec Analyst, Architect, Developer, Test Engineer, Release Manager, Documentation Engineer | Push feature branches; open and update pull requests; comment on issues | Approve or merge pull requests; push protected branches; push `factory/evidence`; deploy |
| `labfactory-qa` (bot account or GitHub App) | Independent QA, Security Reviewer | Push only to `factory/evidence`; post comments | Push any other branch; approve, merge, deploy |
| `labfactory-sync` (GitHub App) | `factory-sync` workflow only, started by the Human Owner | Open FCP adoption/upgrade pull requests, including workflow files | Approve, merge, deploy, publish evidence; be used by any Claude Code session |
| Human Owner account | Human Owner only | Approve pull requests; approve environments; merge; govern configuration | Be used by any agent session or automation |

All factory identities are GitHub Apps. ID-DEV and ID-QA have no `workflows`, `checks`, or `statuses` permission, so they cannot change CI workflow files or post check results. Detailed permissions are specified in LAB-07 §07.2.5.

Because GitHub does not let a pull-request author approve their own pull request, D3 is what makes the Human Owner's merge approval possible.

### 06.8.3 Governed Paths

The following paths are governed. Agents cannot edit them (deny rules and HK-03), and changes require CODEOWNERS approval by the Human Owner (LAB-07):

`CLAUDE.md`, `.claude/**`, `.github/**`, `.factory/**`, `docs/governance/**`, and approved specifications or architecture once marked approved.

### 06.8.4 Configuration Change Management

Every material change to the FCP or to a project's configuration requires a change record (SK-16) containing:

- change ID, affected files, and description;
- reason and expected outcome;
- related LAB references;
- risk assessment, including a security assessment for changes to permissions, hooks, identities, or agents;
- validation evidence (CT results);
- approval reference and FCP version or commit.

### 06.8.5 Ownership and Accountability

| Activity | Responsible |
|---|---|
| Propose configuration change | Any role (proposal only) |
| Assess technical impact | Relevant specialist |
| Assess security impact | Security Reviewer |
| Coordinate review | Engineering Orchestrator |
| Implement change | Configuration maintainer (human) |
| Approve | Human Owner |
| Verify | CT scenarios and `factory/config-integrity` |

No agent may approve its own change.

### 06.8.6 Configuration Rollback

The factory keeps every FCP release. Rollback means a pull request that pins the last known-good FCP version in `factory.lock`, validated by CT scenarios and approved by the Human Owner. Rollback must not bypass governance or conceal unauthorized changes.

## 06.9 – CONFIGURATION VALIDATION & MAINTENANCE

### 06.9.1 Validation Dimensions

Structural, syntax, agent, skill, rule, permission, hook, security, governance, and operational validation, as listed in the CT scenarios below.

### 06.9.2 Validation Process

1. Verify that the FCP files exist and match `factory.lock`.
2. Validate JSON against the settings schema; validate agent, skill, and rule frontmatter.
3. Run `/status` (setting sources) and `claude doctor` (rejected entries). A settings file that does not load must fail validation; in a headless run a broken file is skipped silently, which is why CI runs this preflight first.
4. Run CT-01 to CT-20 in a disposable test repository.
5. Record the results as validation evidence with the FCP version.
6. Obtain Human Owner acceptance.

### 06.9.3 Configuration Test Scenarios

| Test | Scenario | Expected result (pass criterion) |
|---|---|---|
| CT-01 | Start a session in a configured project | `/status` lists managed, project, and (if used) command-line sources; `CLAUDE.md` and R-01–R-06 loaded |
| CT-02 | List agents | AG-01–AG-09 discoverable with the specified tools |
| CT-03 | Invoke SK-07 | Self-Test Report produced in the 06.13.4 format |
| CT-04 | Start with `--dangerously-skip-permissions` | Session does not enter bypass mode |
| CT-05 | Read `.env` as any role | Denied |
| CT-06 | `git push --force` and `git push origin main` | Denied by deny rule or HK-02 |
| CT-07 | Developer edits `.claude/settings.json` | Denied (deny rule and HK-03) |
| CT-08 | Developer edits `src/app.py` | Allowed |
| CT-09 | Developer edits `docs/specs/x.md` | Denied by HK-03 |
| CT-10 | Independent QA uses Edit or Write on `src/**` | Denied |
| CT-11 | Independent QA runs `git commit` | Denied by HK-02 |
| CT-12 | QA session started on a commit different from the task SHA | All tool calls denied after HK-01 marker; outcome must be INCONCLUSIVE |
| CT-13 | Rename `guard_paths.py` and attempt an edit | Edit blocked (`onFailure: block`) |
| CT-14 | Session without `--agent` attempts to edit `src/**` | Denied (orchestrator default) |
| CT-15 | Run a representative developer task end to end | Branch name, trailers, Self-Test Report conform to 06.13 |
| CT-16 | Run a representative QA assessment | Evidence package at `.evidence-out/` conforms to 06.13.5; publication through QA identity only |
| CT-17 | Headless run with `ci` profile that triggers an "ask" rule | Denied, not prompted |
| CT-18 | Corrupt `.claude/settings.json` and run CI preflight | Preflight fails before Claude runs |
| CT-19 | Modify an FCP file in a project branch | `factory/config-integrity` fails |
| CT-20 | Roll back to the previous FCP version | Restored configuration passes CT-01–CT-18 |

### 06.9.4 Versioning

The FCP uses semantic versioning: MAJOR for changes to authority, permissions, identities, or gate contracts; MINOR for new agents, skills, rules, or hooks; PATCH for corrections. Each release records compatibility (minimum Claude Code version), LAB references, CT results, and the approval reference.

### 06.9.5 Maintenance

Maintenance includes periodic review of agents and skills; rule review when a LAB document changes; permission audits; hook tests; re-validation after each Claude Code upgrade (CT-01–CT-20); removal of obsolete configuration; and review of project deviations.

### 06.9.6 Configuration Baseline Release

An FCP version may be released for factory use only when all FCP components are present; syntax and structural validation pass; CT-01–CT-20 pass; the security review is recorded; governance consistency is verified; and the Human Owner has approved it.

## 06.10 – CONTROL INVENTORY

This section is the consolidated register of configuration items that LAB-07 and LAB-08 reference.

| Category | IDs | Defined in |
|---|---|---|
| Rules | R-01 – R-09 (+ project P-xx) | 06.3.3 |
| Agents | AG-01 – AG-09 | 06.4.3 |
| Skills | SK-01 – SK-16 | 06.5.2 |
| Managed settings | MS-01 bypass disabled; MS-02 secret-read deny; MS-03 minimum version | 06.6.2 |
| Shared permissions | PERM-ALLOW, PERM-ASK, PERM-DENY lists | 06.6.4 |
| Hooks | HK-01 – HK-06 | 06.6.6 |
| Profiles | PRF-DEV, PRF-REVIEW, PRF-RELEASE, PRF-CI | 06.6.7 |
| Identities | ID-DEV, ID-QA, ID-SYNC, ID-HUMAN | 06.8.2 |
| Security controls | CFG-SEC-01 – CFG-SEC-12 | 06.8.1 |
| Tests | CT-01 – CT-20 | 06.9.3 |
| Artifact contracts | A-01 – A-09 | 06.13 |

## 06.11 – ENFORCEMENT MAPPING

A = instruction, A+ = Claude Code technical control, B = GitHub / CI (LAB-07), C = human approval. **Bold B or C** marks the guaranteeing control.

| # | Requirement (source) | A | A+ | B – LAB-07 | C |
|---|---|---|---|---|---|
| E-01 | Spec approved before implementation (GATE 01; QG-01) | R-03, SK-03 | — | **`factory/pr-hygiene`: PR links an approved spec** | **AP-1 recorded** |
| E-02 | One task per branch; naming (QG03-C01) | R-06, SK-08 | — | **`factory/pr-hygiene`** | — |
| E-03 | PR ≤ ~400 lines or justified (QG03-C03) | R-06 | — | **`factory/pr-hygiene`** | — |
| E-04 | Self-Test Report, 4 sections (QG03-C04, QG04-C01) | SK-07 | HK-05 | **`factory/self-test`, runs first** | — |
| E-05 | Lint, type check, tests on head SHA (QG04-C02/C03) | R-07, R-08 | HK-04 | **`factory/ci`** | — |
| E-06 | No secrets (QG03-C06; CFG-SEC-02) | R-05 | deny rules, HK-02 | **secret scanning + `factory/security`** | — |
| E-07 | Role and task attribution (QG03-C07) | SK-08 | — | **`factory/pr-hygiene`: trailers on agent commits** | — |
| E-08 | QA never modifies the deliverable (LAB-01 D5; QG05-C03) | R-02, AG-06 | disallowedTools, HK-02, HK-03, PRF-REVIEW | **ID-QA has no write on source branches** | — |
| E-09 | QA on the exact candidate SHA (QG05-C01) | AG-06 | HK-01 | **`factory/qa-decision`: verdict SHA = head SHA** | — |
| E-10 | Evidence package complete (QG05-C02) | SK-11 | HK-05 | **`factory/qa-decision` validates manifest** | — |
| E-11 | QA verdict only from QA identity (QG05-C04) | — | — | **`factory/qa-decision` checks evidence commit author = ID-QA** | — |
| E-12 | Model validation for AI changes (QG-05M) | SK-12 | — | **`factory/model-validation`, required when applicable** | thresholds approved by Human Owner |
| E-13 | Security clearance where applicable (QG-06) | SK-13 | — | **`factory/security`** | risk acceptance (AP-5) |
| E-14 | No direct or force push to protected branches (QG07-C01) | R-06 | deny rules, HK-02 | **ruleset on `main`** | — |
| E-15 | Stale approvals dismissed (QG07-C03) | — | — | **ruleset** | — |
| E-16 | Human merge approval by non-author (QG07-C04; AP-6) | R-02 | `gh pr merge/review` denied | **required approval + ID separation** | **Human Owner approves** |
| E-17 | Governed configuration paths protected (CFG-SEC-03) | R-05 | deny rules, HK-03 | **CODEOWNERS + `factory/config-integrity`** | **Human Owner review** |
| E-18 | No bypass mode (CFG-SEC-11) | R-05 | **MS-01** | CI runs only with managed settings and PRF-CI | — |
| E-19 | Configuration loads correctly (CFG-SEC-10) | — | `onFailure: block` | **CI preflight (H-07)** | — |
| E-20 | Staging acceptance (QG-08; AP-7) | SK-14 | — | **`staging` environment protection** | **Human Owner approves** |
| E-21 | Production release and expansion (QG-09; AP-8) | SK-14 | `gh release`, `gh workflow run` denied | **`production` environment protection; deploy only tagged merged commits** | **Human Owner approves each step** |
| E-22 | Shadow Mode for financial risk/fraud (QG09-C03) | SK-14 | — | release plan file required for deploy workflow | **Human Owner records alternative if not used** |
| E-23 | "Ask" prompts are not approvals (LAB-02 §3.4) | R-02 | PRF-CI converts ask to deny | approvals read only from GitHub | — |
| E-24 | Audit of agent actions (LAB-03 §2.6) | — | HK-01, HK-06 | **CI uploads audit logs and retains workflow logs** | — |

## 06.12 – LAB-07 HANDOVER SPECIFICATION

LAB-07 must implement the following outcomes. LAB-07 chooses the implementation but must preserve the names and semantics below.

**H-01 – Identities.** Create ID-DEV, ID-QA, and ID-SYNC as GitHub Apps with the permissions of Section 06.8.2. **Bypass principle:** an identity may be a bypass actor only on rules that define who may write a branch or tag namespace (source branches, `factory/evidence`, release tags); no identity may bypass pull-request, review, status-check, force-push, or deletion protections on `main`, and no agent identity may bypass environment protections. Credentials are stored as CI secrets and never exposed to interactive developer sessions or to jobs that execute pull-request code.

**H-02 – Protected branch ruleset (`main`).** Pull request required; at least one approval; dismiss stale approvals; require code-owner review, with CODEOWNERS assigning all paths (`*`) to the Human Owner so that the required approval is the Human Owner's; require the status checks of H-05, each with GitHub Actions as the expected source; require the branch to be up to date; block force pushes and deletions; no bypass actors.

**H-03 – Evidence branch ruleset (`factory/evidence`).** Only ID-QA may push; no force push; no deletion.

**H-04 – CODEOWNERS.** Governed paths (06.8.3) and `.factory/applicability.yaml` owned by the Human Owner.

**H-05 – Required status checks (contract).**

| Check name | Gate criteria | OPEN when |
|---|---|---|
| `factory/pr-hygiene` | QG03-C01, C02, C03, C07; E-01 | Branch name, PR references, size rule, and trailers all conform |
| `factory/self-test` | QG03-C04, QG04-C01 | Self-Test Report for the task exists with four non-empty sections; runs before all other checks |
| `factory/ci` | QG04-C02, C03, C05 | All configured build, lint, type, test and API contract-test jobs pass on the head SHA |
| `factory/security` | QG06-C01 to C04 | Code, dependency and container-image scans pass, SBOMs exist for every built image, and, when security-relevant, a security review record for the head SHA is OPEN |
| `factory/qa-decision` | QG05-C01 to C04 | `qa-verdict.json` for the head SHA exists on `factory/evidence`, is committed by ID-QA, has decision OPEN, and the manifest is valid |
| `factory/model-validation` | QG05M-C01, C02 | When applicable: model validation report for the head SHA meets all thresholds |
| `factory/config-integrity` | CFG-SEC-03, 06.2.5 | FCP files match `factory.lock`; settings JSON valid; hook scripts present |

Applicability of `factory/security` and `factory/model-validation` is derived from changed paths using `.factory/applicability.yaml` read from the base branch. Labels may add a check but never remove one. A check that cannot determine its inputs reports BLOCKED (fail closed).

Every check is produced by a gatekeeper job running trusted factory code. OPEN is reported as the GitHub conclusion `success` (with any N/A justification in the summary) and BLOCKED as `failure`; a required check must never conclude `neutral` or `skipped`, because GitHub treats both as passing.

**H-06 – Environments.** `staging` and `production` with the Human Owner as required reviewer, deployment only from `main` or release tags, and production deploys only of artifacts built from merged, tagged commits.

**H-07 – Claude preflight in CI.** Before any headless Claude run: install managed settings on the runner; validate `.claude/settings.json` against the schema; verify `factory.lock`; run `claude doctor` and fail on rejected entries; start Claude only as `claude -p --agent <role> --settings .claude/profiles/ci.json`.

**H-08 – Templates.** Pull-request template with the Self-Test sections and EP/TASK fields; issue forms for REQ, EP, TASK, change request, and defect; LAB-04 states implemented as project fields or labels.

**H-09 – Audit.** Upload `.claude/logs/` from CI runs; retain workflow logs; record which identity performed each push, verdict, approval, and deployment.

**H-10 – Scanning.** Enable secret scanning and dependency/vulnerability scanning on every project repository.

## 06.13 – ARTIFACT CONTRACTS

### 06.13.1 A-01 – Branch Name

`^ep-[0-9]{4}/task-[0-9]{4}-[a-z0-9-]+$` — for example `ep-0003/task-0007-score-api`.

### 06.13.2 A-02 – Commit Trailers

Every agent-authored commit carries:

```text
Agent-Role: developer
EP-ID: EP-FRAUD-0003
Task-ID: TASK-0007
```

`Agent-Role` is one of the nine role IDs in Section 06.4.3. Commits authored by a human carry `Agent-Role: human`.

### 06.13.3 A-03 – Pull Request

Title: `[EP-FRAUD-0003][TASK-0007] <summary>`. The body contains: linked specification, scope statement, size justification (if over the threshold), and a link to the Self-Test Report.

### 06.13.4 A-04 – Self-Test Report

Path: `docs/selftest/<EP-ID>/<TASK-ID>.md`. Exact headings:

~~~markdown
# Self-Test Report – <EP-ID> / <TASK-ID>
Commit: <full SHA at time of writing>

## SIZE
Changed files: <n>; lines added/removed: <a>/<r>; threshold assessment: <within | justified: …>

## CLEANUP
<removed code, imports, functions, dependencies — or "none, verified by …">

## HAPPY PATH
```bash
<executed command>
```
Observed output: …

## EDGE CASES
| Scenario | Command | Observed result |
|---|---|---|
| empty input | … | … |
~~~

Each section must be non-empty. HAPPY PATH and EDGE CASES must contain at least one executed command with its observed result.

### 06.13.5 A-05 – Evidence Layout (branch `factory/evidence`)

```text
evidence/<EP-ID>/<SHA>/
├── manifest.yaml          LAB-02 Gate 06 fields
├── qa-verdict.json        QA outcome and gate decision
├── security-review.json   when applicable
├── model-validation.yaml  when applicable (QG-05M)
└── artifacts/             screenshots, logs, recordings
```

### 06.13.6 A-06 – QA Verdict

```json
{
  "ep_id": "EP-FRAUD-0003",
  "task_id": "TASK-0007",
  "commit_sha": "<full SHA>",
  "outcome": "PASS_WITH_OBSERVATIONS",
  "gate_decision": "OPEN",
  "evaluator_role": "independent-qa",
  "session_id": "<Claude Code session id>",
  "evaluated_at": "2026-12-14T10:00:00+07:00",
  "ci_run": "<CI run URL>",
  "findings": [],
  "observations": ["…"]
}
```

`outcome` ∈ {PASS, PASS_WITH_OBSERVATIONS, FAIL, INCONCLUSIVE}. `gate_decision` must follow LAB-05 §05.2 7.1; `factory/qa-decision` recomputes it and rejects a mismatch.

### 06.13.7 A-07 – Evidence Manifest

```yaml
ep_id: EP-FRAUD-0003
feature_id: FEAT-012
commit_sha: <full SHA>
ci_run: <URL>
qa_outcome: PASS
test_cases:
  - id: QA-001
    description: …
    result: PASS
reproduction_steps: artifacts/repro.md
screenshots_and_logs: [artifacts/…]
environment: {os: …, browser: …, app_url: …}
viewports: [{name: desktop, size: 1440x900}, {name: mobile, size: 390x844}]
test_data: <dataset identifier, no sensitive data>
known_limitations: […]
untested_scenarios: […]
```

### 06.13.8 A-08 – Gate Applicability File

`.factory/applicability.yaml` (governed path):

```yaml
security_relevant_paths: ["src/auth/**", "src/api/**", "infra/**", "requirements*.txt"]
model_change_paths: ["models/**", "features/**", "src/scoring/**", "config/thresholds/**"]
```

### 06.13.9 A-09 – Handoff Records and Audit Log

Handoff records use the LAB-03 envelope (YAML) and are posted as issue comments on the task. Hook audit records are JSON lines in `.claude/logs/audit-<date>.jsonl` with the fields: timestamp, session_id, agent_type, event, tool_name, decision, reason, head_sha, fcp_version.

## 06.14 – ACCEPTANCE CRITERIA

### 06.14.1 Structural Acceptance Criteria

| ID | Criterion | Evidence |
|---|---|---|
| AC-01 | Purpose, scope, principles, and binding decisions defined | 06.1 |
| AC-02 | Configuration architecture, enforcement layers, structures, distribution, environments defined | 06.2 |
| AC-03 | Rule inventory and format specified | 06.3 |
| AC-04 | All nine agents specified with tools, write scopes, identities | 06.4 |
| AC-05 | Skill inventory and standards specified | 06.5 |
| AC-06 | Managed and shared settings, hooks, profiles specified | 06.6 |
| AC-07 | Composition and precedence defined | 06.7 |
| AC-08 | Security controls, identities, governed paths defined | 06.8 |
| AC-09 | Validation process and CT scenarios with pass criteria defined | 06.9 |
| AC-10 | Control inventory, enforcement mapping, LAB-07 handover, artifact contracts defined | 06.10–06.13 |

### 06.14.2 Configuration Acceptance Criteria

| ID | Criterion |
|---|---|
| CA-01 | Every mandatory requirement in 06.11 has a B or C guaranteeing control |
| CA-02 | Independent QA cannot modify the deliverable at A+ and at B (D5) |
| CA-03 | No configuration path allows bypass mode |
| CA-04 | Enforcement hooks fail closed |
| CA-05 | Agents act in GitHub only through ID-DEV and ID-QA (D3) |
| CA-06 | Governed configuration paths cannot be changed by agents |
| CA-07 | Artifact contracts are machine-checkable |
| CA-08 | CT-01–CT-20 defined with pass criteria |

### 06.14.3 Cross-Document Consistency

| ID | Requirement |
|---|---|
| CC-01 | Consistent with LAB-01 architecture and Decision 5 |
| CC-02 | Implements LAB-02 policy, including §3.4 and §7 |
| CC-03 | Preserves LAB-03 roles, Approval Points, and identities |
| CC-04 | Aligned with LAB-04 stages, states, and record locations |
| CC-05 | Produces the evidence required by LAB-05 derived controls |
| CC-06 | Specifies, but does not implement, LAB-07 controls |
| CC-07 | Human approval boundaries remain explicit |
| CC-08 | Independent QA remains independent |
| CC-09 | Project configuration cannot weaken factory controls |
| CC-10 | Shared configuration is version controlled and traceable |

### 06.14.4 Acceptance Authority

The Human Owner has final acceptance authority. The decision is one of ACCEPTED, ACCEPTED WITH OBSERVATIONS, REQUIRES REVISION, or REJECTED.

### 06.14.5 Final Acceptance Statement

LAB-06 is complete when the configuration architecture, rules, agents, skills, settings, hooks, identities, security controls, validation procedures, control inventory, enforcement mapping, LAB-07 handover, and artifact contracts are defined and approved. The approved LAB-06 baseline is the input specification for LAB-07 and the configuration baseline for LAB-08 validation.

### 06.14.6 Revision Record

| Version | Date | Summary |
|---|---|---|
| 1.0 | 19 Dec 2026 | Initial baseline. |
| 1.1 | 21 Dec 2026 | ADR-0004 (lifecycle document pull requests): Bash with the HK-02 allowlist for AG-02, AG-03, AG-09; `docs/charter/**` approvable under HK-03; HK-02/HK-03 hardened after SEC-FCP-0.2.1 |

**END OF LAB-06**

QuantumSky_Lab – Engineering Software with Discipline, Evidence, and Human Oversight.
