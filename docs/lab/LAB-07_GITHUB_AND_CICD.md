# LAB-07 – GITHUB AND CI/CD SPECIFICATION

**Document Type:** Engineering Factory Technical Enforcement Specification  
**Document ID:** LAB-07  
**Version:** 1.1  
**Status:** BASELINE SPECIFICATION FOR APPROVAL – implementation pending  
**Owner:** QuangAPL (Human Owner)  
**Date:** 19 December 2026  
**Repository:** QuantumSky_Lab  
**Predecessors:** LAB-01, LAB-02, LAB-03, LAB-04, LAB-05, LAB-06  
**Next Work Package:** LAB-08 – Factory Validation  
**Language:** English

> **Platform validation note.** GitHub behaviors cited in this specification (status-check conclusions, skipped jobs, expected check source, GitHub App `workflows` permission, ruleset rules and bypass) were checked against GitHub documentation in December 2026. They are plan- and version-dependent and must be re-validated in LAB-08.

---

## 07.1 – GITHUB & CI/CD CHARTER

### 07.1.1 Purpose

LAB-07 defines the GitHub repository governance, identity controls, CI/CD pipelines, evidence publication, and deployment protections required to enforce the QuantumSky_Lab engineering factory.

It implements the Layer B controls specified in LAB-02 and LAB-06.

The primary objective is to ensure that mandatory engineering, quality, security, approval, and traceability requirements are technically enforced outside Claude Code's agent execution environment.

LAB-07 converts the requirements and contracts defined in LAB-06 into operational GitHub and CI/CD controls.

### 07.1.2 Scope

LAB-07 covers:

1. GitHub identities and access control.
2. Repository governance and protected branches.
3. Pull request governance and engineering workflow integration.
4. CI pipelines and required status checks.
5. Independent QA execution and evidence publication.
6. Security and dependency scanning.
7. Staging and production deployment controls.
8. Audit logging and traceability.
9. CI/CD implementation and operational validation.

### 07.1.3 Out of Scope

| Work Package | Responsibility |
|---|---|
| LAB-01 | Factory architecture and architectural decisions |
| LAB-02 | Governance policies and enforcement requirements |
| LAB-03 | Agent roles, responsibilities, identities, and Approval Points |
| LAB-04 | Engineering lifecycle, workflow states, and handoffs |
| LAB-05 | Canonical Quality Gate catalog and gate criteria |
| LAB-06 | Claude Code configuration, hooks, agents, skills, settings, and artifact contracts |
| LAB-08 | End-to-end factory operational validation |
| LAB-09 | Project onboarding and initialization |

LAB-07 implements the technical enforcement requirements without redefining the governing policies, roles, workflows, or Quality Gates.

### 07.1.4 Enforcement Principles

The following principles are mandatory:

- **Independent Enforcement:** Critical controls must operate outside the agent execution environment.
- **Identity Separation:** Human and AI identities must remain distinct.
- **Least Privilege:** Each identity receives only the permissions required by its responsibilities.
- **Protected by Default:** Protected branches and environments must reject unauthorized operations.
- **Fail Closed:** Missing, failed, invalid, or inconclusive mandatory checks must block progression.
- **Evidence-Based:** Gate decisions must be supported by verifiable, traceable evidence.
- **Same-Revision Verification:** Verification results must refer to the exact revision being evaluated.
- **Human Approval Integrity:** Human approvals must originate from the authorized human identity.
- **No Agent Self-Approval:** AI identities cannot approve or merge their own work.
- **Traceability:** Every material engineering action must be attributable to a task, role, identity, revision, and execution record.

### 07.1.5 Binding Decisions

LAB-07 shall implement the following binding decisions from LAB-06:

| ID | Binding Decision | LAB-07 Obligation |
|---|---|---|
| D1 | One canonical Quality Gate catalog | Enforce QG-01–QG-10 and QG-05M without introducing competing gate catalogs |
| D2 | Assessment outcomes and gate decisions are separate | Validate the assessment outcome and independently determine OPEN or BLOCKED |
| D3 | Dedicated non-human GitHub identities | Use ID-DEV and ID-QA for agent operations; reserve ID-HUMAN for human approvals |
| D4 | Versioned Factory Configuration Package | Enforce FCP version and hash integrity through explicit pull requests |
| D5 | Independent QA on a separate clone at candidate SHA | Enforce QA identity, evidence isolation, candidate SHA integrity, and publication rules |

No implementation choice may weaken these decisions.

### 07.1.6 Platform Prerequisites

The controls in this specification assume the following platform conditions. A project repository that does not meet them cannot be onboarded (LAB-09).

| ID | Prerequisite | Reason |
|---|---|---|
| PR-01 | Project repositories are owned by a GitHub account controlled by the Human Owner: a **personal account** (default) or an organization (ADR-0001) | GitHub Apps can be installed per repository on either account type, and CODEOWNERS names the Human Owner directly, so no organization teams are required |
| PR-02 | Plan supports rulesets, required status checks, and CODEOWNERS enforcement for the repository's visibility. Default: **public repository on GitHub Free**. A private repository requires a paid plan; where its plan does not provide environment required reviewers, the compensating release control below applies | On Free, Pro, and Team plans, rulesets and protected branches for private repositories require a paid plan, and environment required reviewers are available only for public repositories |
| PR-03 | ID-DEV, ID-QA, and ID-SYNC are implemented as **GitHub Apps** | Apps receive short-lived installation tokens, explicit fine-grained permissions (including the separate `workflows` permission), verified bot commits, and can be named as ruleset bypass actors and expected check sources |
| PR-04 | GitHub Actions is the only CI system that produces required checks | Required checks are pinned to the GitHub Actions app as the expected source (07.6.3) |
| PR-05 | Secret scanning with push protection, and dependency alerts, are available | Required by 07.8 |

Where the account's plan does not provide audit-log streaming, audit events are exported on a schedule (07.10.4).

**Account model (ADR-0001).** The factory repository and non-confidential project repositories (including the pilot) are public repositories under the Human Owner's personal account on GitHub Free. The following conditions apply:

1. A public repository must never contain secrets, credentials, client data, or client source code. Secret scanning with push protection is enabled (PR-05).
2. GitHub Actions requires approval before running workflows for pull requests from all outside contributors and forks. Workflows triggered by forks receive no secrets, and `pull_request_target` must not check out or execute code from the fork.
3. A repository holding client code or data is private and is placed on a paid plan before onboarding (PR-02).
4. **Compensating release control.** Where a private repository's plan does not provide environment required reviewers, production deployment runs only from a release tag protected by R-TAG, which only ID-HUMAN, or the release workflow ID-HUMAN starts, may create; the deployment workflow refuses any other ref. Creating the tag is the Human Owner's release approval (AP-8).
5. GH-00 must confirm that, on the chosen account type, repository rulesets accept the factory GitHub Apps as bypass actors (R-EVID, R-SRC) and as expected check sources. If they do not, the repositories are transferred to a free organization owned by the Human Owner; no specification control is weakened to fit the account.

### 07.1.7 Gate Decision and GitHub Check Conclusion

The factory gate decision (LAB-05) and the GitHub check conclusion are different concepts. They are mapped as follows and must never be used interchangeably:

| Factory gate decision | GitHub check conclusion produced |
|---|---|
| OPEN (PASS, PASS WITH OBSERVATIONS, or justified NOT APPLICABLE) | `success` – the check summary states the recorded outcome and any observations or the N/A justification |
| BLOCKED (FAIL, INCONCLUSIVE, missing input, wrong revision, unauthorized source) | `failure` |

GitHub treats `success`, `neutral`, and `skipped` as passing for required checks. Factory gatekeeper jobs must therefore **never** conclude a required check as `neutral` or `skipped`, and must never rely on a job being skipped to express "not applicable". A justified NOT APPLICABLE is an explicit `success` with the justification in the summary.

### 07.1.8 Relationship to LAB-08

LAB-07 is complete when the mechanisms specified here are implemented and each has recorded acceptance-test evidence (Section 07.12). LAB-07 does not certify that the factory works end to end.

LAB-08 validates the integrated factory in realistic scenarios, including the assumptions this document makes about GitHub plan features, GitHub Actions behavior, and the deployed Claude Code version.

### 07.1.9 Terminology

*EP* means **Engineering Package** (LAB-02 Section 1.2). *Gatekeeper job* means a GitHub Actions job that executes only trusted factory code and produces a required check (07.2.6). *Untrusted execution* means any job that executes code from the pull request head.

---

## 07.2 – ENFORCEMENT ARCHITECTURE

### 07.2.1 Architecture Overview

LAB-07 implements the independent technical enforcement layer.

The logical architecture is:

```text
                    HUMAN GOVERNANCE
                    ┌───────────────┐
                    │ Human Owner   │
                    │ ID-HUMAN      │
                    └───────┬───────┘
                            │
                     Human Approvals
                            │
                            ▼
┌─────────────────────────────────────────────────────┐
│                   GITHUB PLATFORM                   │
│                                                     │
│  Repository Governance                              │
│  ├── Protected Branch Rulesets                      │
│  ├── CODEOWNERS                                     │
│  ├── Pull Request Controls                          │
│  ├── Issue and Task Records                         │
│  ├── Evidence Branch                                │
│  └── Deployment Environments                        │
│                                                     │
│  Agent Identities                                   │
│  ├── ID-DEV                                         │
│  ├── ID-QA                                          │
│  └── ID-SYNC (factory-sync only)                    │
└────────────────────────┬────────────────────────────┘
                         │
                    Events / PRs
                         │
                         ▼
┌─────────────────────────────────────────────────────┐
│                     CI/CD                           │
│                                                     │
│  Preflight                                         │
│  ├── Managed Settings                              │
│  ├── FCP Integrity                                 │
│  └── Configuration Validation                      │
│                                                     │
│  Required Checks                                   │
│  ├── factory/pr-hygiene                            │
│  ├── factory/self-test                             │
│  ├── factory/ci                                    │
│  ├── factory/security                              │
│  ├── factory/qa-decision                           │
│  ├── factory/model-validation                      │
│  └── factory/config-integrity                      │
│                                                     │
│  Release Controls                                  │
│  ├── Staging                                       │
│  └── Production                                    │
│                                                     │
│  Audit & Evidence                                  │
└─────────────────────────────────────────────────────┘
```

### 07.2.2 Enforcement Layers

LAB-07 implements Layer B of the approved enforcement architecture.

| Layer | Name | Mechanism | Responsibility |
|---|---|---|---|
| A | Instruction | Rules, CLAUDE.md, agent instructions, skills | Guide agent behavior |
| A+ | Agent-side technical control | Claude Code permissions and hooks | Restrict actions inside agent execution |
| B | Independent technical enforcement | GitHub, CI/CD, identities, rulesets, environments | Prevent unauthorized progression independently of agents |
| C | Human governance | Recorded Human Owner approvals | Provide accountable human authorization |

Every mandatory control identified in LAB-06 Section 06.11 must have an effective B or C control.

Layer A and A+ controls must not be treated as substitutes for required Layer B enforcement.

### 07.2.3 Trust Boundaries

The implementation shall maintain the following trust boundaries:

1. Agent sessions are not trusted to self-report successful completion.
2. Agent-provided artifacts are inputs to validation, not proof of their own validity.
3. GitHub identity and repository permissions determine who may perform repository operations.
4. CI checks independently validate submitted artifacts and repository state.
5. Human approvals are read from GitHub's recorded review or environment approval mechanisms.
6. Evidence publication is accepted only from the designated QA identity.
7. Deployment workflows consume only authorized revisions and artifacts.

### 07.2.4 Workflow Trigger Model

CI/CD workflows may be triggered by:

- Pull request creation and synchronization.
- Push events to designated branches.
- Issue or task events where automation is approved.
- Evidence publication events.
- Release tag creation.
- Environment deployment approval.
- Scheduled security and dependency scans.
- Explicitly authorized administrative workflows.

All triggers must be restricted to the minimum required event types and permissions.

Untrusted pull request code must not receive privileged repository secrets or deployment credentials.

### 07.2.5 GitHub and CI/CD Permission Model

CI workflows must use explicit minimal permissions.

The default workflow permission should be read-only.

Write permissions must be granted only to the specific job and identity that requires them.

Examples:

| Operation | Required Permission |
|---|---|
| Read source repository | Contents: read |
| Read PR metadata | Pull requests: read |
| Read task issues | Issues: read |
| Publish PR comments | Pull requests: write or Issues: write, as applicable |
| Publish QA evidence | Contents: write (ID-QA token); the restriction to `factory/evidence` is enforced by rulesets, because token permissions cannot be scoped to a branch |
| Create release metadata | Contents: write, subject to release controls |
| Deploy to protected environment | Deployment authorization and environment approval |

Permissions must be reviewed for every workflow and job.

**GitHub App permissions per identity (baseline).**

| Permission | ID-DEV | ID-QA | ID-SYNC |
|---|---|---|---|
| Contents | write | write (effective only on `factory/evidence` via rulesets) | write |
| Pull requests | write | write (comments only by policy) | write |
| Issues | write | write (comments only by policy) | read |
| Workflows | **none** | **none** | write |
| Checks, Commit statuses | **none** | **none** | **none** |
| Actions, Environments, Deployments, Administration | **none** | **none** | **none** |
| Metadata | read | read | read |

Because GitHub refuses to let a GitHub App create or update files under `.github/workflows/` without the `workflows` permission, ID-DEV and ID-QA cannot alter CI workflow definitions. Because they have no Checks or Commit-status permission, they cannot post a check result.

### 07.2.6 Trusted and Untrusted Execution

Every CI job belongs to exactly one class:

| Class | Executes | May hold | Must not hold |
|---|---|---|---|
| Untrusted execution | Code from the pull-request head (build, tests, the application under QA) | Read-only `GITHUB_TOKEN` (`contents: read`); the model API key only in the QA assessment job | Any identity credential; `checks`, `statuses`, `actions`, `contents: write` permissions; deployment secrets |
| Gatekeeper | Only trusted factory check code, checked out from the factory repository at the FCP version pinned on the **base** branch, or from the base ref | Minimal permissions to read the repository and evidence branch | Code or scripts taken from the pull-request head (PR content is read only as data) |
| Publisher | Trusted publication code only | ID-QA installation token | Any code from the pull-request head |
| Deployer | Trusted deployment workflow on `main` or a release tag | Environment-scoped deployment secrets after approval | Code from unmerged revisions |

Rules:

1. Required checks (07.6.3) are produced **only** by gatekeeper jobs. A gatekeeper may consume results and artifacts of untrusted jobs, but treats them as data to be validated.
2. Applicability rules (`.factory/applicability.yaml`), model thresholds, and expected FCP hashes are read from the base branch or the factory repository, never from the pull-request head.
3. Untrusted jobs must not be able to influence a required check except through the data the gatekeeper validates.

---

## 07.3 – GITHUB IDENTITY & ACCESS CONTROL

### 07.3.1 Purpose

This section establishes the GitHub identity and access model required to preserve separation between AI engineering activities and human governance.

### 07.3.2 Required Identities

LAB-07 shall implement the following identities:

| Identity ID | Identity | Used By | Authorized Operations |
|---|---|---|---|
| ID-DEV | `labfactory-dev` | Orchestrator, Spec Analyst, Architect, Developer, Test Engineer, Release Manager, Documentation Engineer | Push feature branches, create/update PRs, comment on issues |
| ID-QA | `labfactory-qa` | Independent QA, Security Reviewer | Publish evidence to `factory/evidence`, post QA/security comments |
| ID-SYNC | `labfactory-sync` | `factory-sync` workflow only, started by the Human Owner (no agent session) | Open FCP adoption/upgrade pull requests, including changes to `.github/workflows/**` |
| ID-HUMAN | Human Owner account | Human Owner | Approve PRs, approve protected environments, merge, govern configuration |

The agent and automation identities are implemented as GitHub Apps (PR-03). Machine-user accounts with personal access tokens are not permitted for factory identities, because they cannot be restricted from modifying workflows as precisely and produce long-lived credentials.

ID-SYNC exists because the Human Owner cannot approve a pull request that the Human Owner authored. Governed configuration changes are therefore authored by ID-SYNC and approved by ID-HUMAN (07.4.7).

### 07.3.3 ID-DEV Restrictions

ID-DEV may:

- Push feature branches.
- Open and update pull requests.
- Comment on issues and task records.
- Publish non-authoritative task coordination records where permitted.

ID-DEV must not:

- Approve pull requests.
- Merge pull requests.
- Push directly to protected branches.
- Push to `factory/evidence`.
- Approve protected environments.
- Deploy to staging or production.
- Bypass repository rulesets, except the branch-namespace rule R-SRC that defines where ID-DEV may write (07.4.3A).
- Modify `.github/workflows/**` (no `workflows` permission).
- Create check runs or commit statuses.

### 07.3.4 ID-QA Restrictions

ID-QA may:

- Publish evidence to `factory/evidence`.
- Post QA and security review comments.
- Publish QA verdicts and associated evidence records.

ID-QA must not:

- Push to feature branches.
- Modify application source branches.
- Approve or merge pull requests.
- Deploy to any environment.
- Bypass branch protection or rulesets, except the evidence-branch rule R-EVID that makes ID-QA its only writer (07.4.4).
- Modify workflows, or create check runs or commit statuses.

### 07.3.5 ID-HUMAN Restrictions and Responsibilities

ID-HUMAN is reserved for the Human Owner.

It is the only identity used for the human approvals defined by the factory governance baseline.

Human approval actions include:

- Required pull request approval.
- Approval of governed configuration changes.
- Staging acceptance.
- Production deployment authorization.
- Other Approval Points reserved for the Human Owner.

No agent session or automated process may use ID-HUMAN credentials.

ID-HUMAN must not be a bypass actor on R-MAIN or R-EVID. Its only bypass is the namespace rule R-SRC (and R-TAG for releases). Emergency bypass follows 07.11.8.

### 07.3.5A ID-SYNC Restrictions

ID-SYNC may open and update pull requests that adopt or upgrade the FCP, including governed paths and workflow files. It may not approve, merge, deploy, publish evidence, or be used by any Claude Code session. Its credentials are available only to the `factory-sync` workflow, which only the Human Owner can start.

### 07.3.6 Credential Management

Credentials must:

1. Be stored as approved CI secrets or through an approved credential provider.
2. Never be committed to source control.
3. Never be exposed to interactive Developer sessions.
4. Be scoped to the relevant identity and repository.
5. Be rotated and revoked through an approved process.
6. Be unavailable to untrusted pull request execution.
7. Be audited for use.

Where GitHub Apps are used, installation permissions must be minimized and repository-scoped wherever practical.

### 07.3.7 Identity Verification

Every operation requiring an identity-specific authorization must be verified using GitHub's authenticated identity and event metadata.

Commit author text, commit trailers, PR descriptions, or agent declarations alone are not sufficient proof of identity.

The CI/CD system must distinguish:

- Git commit author.
- Git commit committer.
- Authenticated GitHub actor.
- Workflow execution identity.
- Evidence publisher identity.
- Human reviewer identity.

Attribution rules enforced by `factory/pr-hygiene`:

1. Every commit pushed by an agent must be a verified commit whose committer is the ID-DEV App bot.
2. A commit carrying `Agent-Role: human` must not have the ID-DEV, ID-QA, or ID-SYNC bot as author or committer.
3. A commit whose committer is a factory bot must carry an `Agent-Role` value permitted for that identity (ID-DEV: the seven development roles; ID-SYNC: `factory-sync`).

### 07.3.8 Identity Acceptance Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| IDT-01 | ID-DEV pushes a feature branch | Allowed |
| IDT-02 | ID-DEV pushes to `main` | Denied |
| IDT-03 | ID-DEV pushes to `factory/evidence` | Denied |
| IDT-04 | ID-DEV approves a pull request | Denied |
| IDT-05 | ID-DEV merges a pull request | Denied |
| IDT-06 | ID-QA publishes to `factory/evidence` | Allowed |
| IDT-07 | ID-QA pushes to a source branch | Denied |
| IDT-08 | ID-QA approves or merges a pull request | Denied |
| IDT-09 | Inventory of CI secrets and runner configuration | No ID-HUMAN credential exists in any secret store, workflow, or runner |
| IDT-10 | Human Owner approves a pull request as a non-author | Allowed |
| IDT-11 | ID-DEV pushes a change to `.github/workflows/` | Rejected by GitHub (no `workflows` permission) |
| IDT-12 | ID-DEV or ID-QA creates a check run or commit status | Denied |
| IDT-13 | ID-SYNC opens an FCP upgrade PR; Human Owner approves | Allowed; CODEOWNERS satisfied |
| IDT-14 | A commit committed by ID-DEV claims `Agent-Role: human` | `factory/pr-hygiene` BLOCKED |

---

## 07.4 – REPOSITORY GOVERNANCE & PROTECTION

### 07.4.1 Purpose

Repository governance protects source code, engineering records, configuration, and evidence against unauthorized or unreviewed changes.

### 07.4.2 Branch Model

The baseline branch model consists of:

| Branch | Purpose | Write Authority |
|---|---|---|
| `main` | Protected integration baseline | Authorized merge process only |
| `feature branches` | Task-level engineering changes | ID-DEV within approved scope |
| `factory/evidence` | Independent QA evidence and verdicts | ID-QA only |
| `v*` release tags | Identify approved release revisions | Human Owner or the release workflow started by the Human Owner (ruleset R-TAG) |

Feature branches must follow LAB-06 Artifact Contract A-01:

```text
ep-<4-digit EP number>/task-<4-digit task number>-<slug>
```

Example:

```text
ep-0003/task-0007-score-api
```

### 07.4.3 Main Branch Ruleset

The `main` branch must have a protected ruleset with the following requirements:

1. Pull request required for changes.
2. At least one approval required.
3. Approval must come from the Human Owner. This is enforced by requiring code-owner review with a CODEOWNERS rule that assigns **all paths** (`*`) to the Human Owner (07.4.5). A required approval count alone is insufficient, because any collaborator with write access could approve.
4. Stale approvals must be dismissed when new commits are pushed. Approval of the most recent push by someone other than its author is **not** required (`require_last_push_approval: false`, ADR-0004): with a single Human Owner it only prevented him from approving after his own edit, while any later push still dismisses his approval.
5. Required CODEOWNERS review must be satisfied.
6. Required status checks from Section 07.6 must pass, each pinned to **GitHub Actions** as its expected source, so that a status with the same name from any other source does not satisfy the rule.
7. Force pushes are blocked.
8. Branch deletion is blocked.
9. No agent identity is granted a bypass exception.
10. No unauthorized administrator or automation bypass is permitted.

11. The branch must be up to date with `main` before merging. Updating the branch creates a new head SHA, so all required checks, including `factory/qa-decision`, are re-evaluated for that SHA (07.6.12).

Rulesets must be configured to apply to all relevant changes, including changes submitted by automation. The ruleset is named **R-MAIN**.

### 07.4.3A Source Branch and Tag Rulesets

| Ruleset | Target | Rules | Bypass actors |
|---|---|---|---|
| R-SRC | All branches except `main` and `factory/evidence` | Restrict creations, updates, deletions | ID-DEV, ID-SYNC, ID-HUMAN (for these restrict rules only) |
| R-TAG | Tags `v*` | Restrict creations, updates, deletions | Release workflow identity started by ID-HUMAN; ID-HUMAN |

**Bypass principle.** A bypass actor is permitted only on rules that *define who may write a namespace* (R-SRC, R-EVID, R-TAG). No actor may bypass pull-request, review, status-check, force-push, or deletion protections on `main` (R-MAIN). This principle refines LAB-06 H-01 (see LAB-06).

Effect: ID-QA cannot write any source branch (R-SRC), and ID-DEV cannot write `factory/evidence` (R-EVID).

### 07.4.4 Evidence Branch Ruleset

The `factory/evidence` branch must enforce:

- Only ID-QA may create, update, or push (ruleset **R-EVID**: restrict creations/updates/deletions; ID-QA is its only bypass actor).
- Force pushes are prohibited.
- Branch deletion is prohibited.
- Evidence publication must be traceable to an authorized QA execution.
- Evidence records must be immutable after publication. Because a ruleset cannot prevent a later commit from editing an earlier file, the gatekeeper verifies **append-only** history: the files under `evidence/<EP-ID>/<SHA>/` must have been added in a single publication commit and never modified or deleted afterwards. A violation makes `factory/qa-decision` BLOCKED for that SHA.

ID-DEV and ID-HUMAN must not be used to publish QA verdicts.

### 07.4.5 CODEOWNERS

CODEOWNERS must identify the Human Owner as the required reviewer for governed paths.

At minimum, the following paths must be protected:

```text
*                      @<human-owner>
/CLAUDE.md             @<human-owner>
/.claude/              @<human-owner>
/.github/              @<human-owner>
/.factory/             @<human-owner>
/docs/governance/      @<human-owner>
/docs/specs/           @<human-owner>
/docs/architecture/    @<human-owner>
/docs/adr/             @<human-owner>
```

The `*` line makes the Human Owner the required approver of every pull request, which is how R-MAIN enforces "approval by the Human Owner". The explicit lines document the governed paths and remain correct if additional owners are later added to `*`.

Approved specifications and architecture documents are protected by the same ownership. A specification is **approved** only when it is on `main` with front-matter `status: approved`, which can only occur through a pull request approved by the Human Owner (AP-1).

The `.factory/applicability.yaml` file must be owned by the Human Owner.

CODEOWNERS review is necessary but does not replace other required status checks or approval controls.

### 07.4.6 Configuration Integrity

The required check `factory/config-integrity` must verify:

1. FCP-owned files match the hashes in `.claude/factory.lock`.
2. The pinned FCP version and source commit are valid.
3. Required configuration files exist.
4. Settings JSON is syntactically valid and schema-compatible.
5. Required hook scripts exist.
6. Governed configuration paths have not been modified outside the approved update process.
7. No unauthorized configuration additions weaken factory controls.

Any integrity failure must block the pull request.

### 07.4.7 Repository Configuration Change Process

Changes to governed paths must follow this sequence:

1. Create a configuration change record.
2. Prepare the proposed change through an authorized human maintainer, in the factory repository (FCP) or the project's configuration source.
3. The Human Owner starts the `factory-sync` workflow, which opens the pull request as ID-SYNC.
4. Run configuration integrity and validation checks.
5. Obtain Security Reviewer assessment when security-sensitive.
6. Obtain required Human Owner review and approval.
7. Merge through the protected branch process.
8. Record the approved configuration version.

Factory configuration upgrades must follow LAB-06 Decision D4 and must not silently modify project repositories.

### 07.4.8 Repository Protection Acceptance Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| RGT-01 | Direct push to `main` | Denied |
| RGT-02 | Force push to `main` | Denied |
| RGT-03 | Delete `main` | Denied |
| RGT-04 | Merge without required checks | Denied |
| RGT-05 | Merge without required approval | Denied |
| RGT-06 | Modify governed paths without CODEOWNERS review | Blocked |
| RGT-07 | Modify FCP-owned file without lock update | `factory/config-integrity` fails |
| RGT-08 | ID-DEV pushes to evidence branch | Denied |
| RGT-09 | ID-QA pushes to evidence branch | Allowed |
| RGT-10 | Attempt to bypass rulesets using an agent identity | Denied |
| RGT-11 | ID-QA pushes a source branch | Denied (R-SRC) |
| RGT-12 | Status `factory/ci` posted by a non-Actions source | Does not satisfy R-MAIN |
| RGT-13 | Evidence file modified after publication | `factory/qa-decision` BLOCKED |
| RGT-14 | ID-DEV creates a `v*` tag | Denied (R-TAG) |
| RGT-15 | PR approved only by a non-owner collaborator | Merge blocked (code-owner review) |

---

## 07.5 – PULL REQUEST & ENGINEERING WORKFLOW

### 07.5.1 Purpose

This section defines how GitHub implements the engineering task and pull request controls required by LAB-04 and LAB-06.

It does not redefine the engineering lifecycle or workflow states.

### 07.5.2 Task and Pull Request Traceability

Every implementation pull request must be traceable to:

- An Engineering Package (EP) whose authorization (AP-0) is recorded.
- A Task.
- An approved specification.
- The candidate source revision.
- The responsible agent role or human contributor.
- The Self-Test Report.
- The required verification evidence.

A pull request that cannot be associated with an authorized task must not progress.

Lifecycle document pull requests (Project Charter on `charter/<slug>`, specification on `ep-NNNN/spec-<slug>`, architecture on `ep-NNNN/arch-<slug>`) have no task and no Self-Test Report. They are recognised only when every changed path is in the document area of their class, are authored by the development identity, and are traced to the EP (AP-0) and, for architecture, to the approved specification (ADR-0004).

Verification rules for `factory/pr-hygiene`:

- **EP authorization:** the EP issue carries the label `ep-authorized`, and the issue-event history shows that this label was applied by ID-HUMAN. A label applied by any other actor does not count.
- **Approved specification:** the linked specification exists on `main` with `status: approved` in its front matter (07.4.5).
- **Task:** the TASK issue exists, belongs to the EP, and is in an executable LAB-04 state (READY or IN_PROGRESS).

### 07.5.3 Branch Naming

The branch name must conform to LAB-06 Artifact Contract A-01:

```regex
^ep-[0-9]{4}/task-[0-9]{4}-[a-z0-9-]+$
```

One task must be implemented per branch.

### 07.5.4 Commit Attribution

Every agent-authored commit must contain the required trailers defined by LAB-06 Artifact Contract A-02.

Example:

```text
Agent-Role: developer
EP-ID: EP-FRAUD-0003
Task-ID: TASK-0007
```

The `Agent-Role` value must match one of the approved logical role IDs.

Human-authored commits must use:

```text
Agent-Role: human
```

The CI system must validate trailer syntax and consistency with the associated task and pull request.

Trailers provide attribution metadata. They do not independently prove authenticated identity.

### 07.5.5 Pull Request Contract

Every implementation PR must conform to LAB-06 Artifact Contract A-03.

Title format:

```text
[EP-FRAUD-0003][TASK-0007] <summary>
```

Required PR body information:

- Linked approved specification.
- Scope statement.
- Size justification when the change exceeds the defined threshold.
- Link to the Self-Test Report.
- Relevant evidence and task references.

**Size rule (QG03-C03).** Changed lines = additions + deletions, excluding files matching the governed list `.factory/size-exclusions` (lock files, generated code, snapshots, vendored files). Threshold: 400.

| Situation | `factory/pr-hygiene` result |
|---|---|
| ≤ 400 changed lines | OPEN |
| > 400 with a non-empty "Size Justification" section in the PR body | OPEN with observation (PASS WITH OBSERVATIONS), shown in the check summary |
| > 400 without justification | BLOCKED |

The justification does not make the size acceptable by itself: the Human Owner evaluates it when deciding AP-6, consistent with LAB-05 QG03-C03.

### 07.5.6 Self-Test Report

Every implementation task must provide the Self-Test Report at:

```text
docs/selftest/<EP-ID>/<TASK-ID>.md
```

It must contain the four required sections:

1. SIZE
2. CLEANUP
3. HAPPY PATH
4. EDGE CASES

The HAPPY PATH and EDGE CASES sections must include executed commands and observed results.

The exact report structure is governed by LAB-06 Artifact Contract A-04.

The `Commit:` line of the report necessarily refers to a commit **earlier** than the head, because committing the report creates a new commit. The check verifies that it names an ancestor of the head SHA within the pull request. Fresh evidence for the head SHA comes from `factory/ci`, not from the report.

### 07.5.7 Pull Request Status Requirements

A pull request must not be mergeable unless all applicable required checks are successful.

A missing, pending, failed, or inconclusive mandatory check blocks merge.

An administrative or agent comment stating that work is complete does not replace a required check.

### 07.5.8 GitHub Issue and Project Templates

LAB-07 shall provide:

- Pull request template.
- REQ issue form.
- EP issue form.
- TASK issue form.
- Change request issue form.
- Defect issue form.

The templates must capture the information required by LAB-04 and the LAB-03 handoff envelope.

LAB-04 workflow states shall be represented through approved GitHub project fields, labels, or equivalent structured metadata.

The implementation must preserve the meaning of the LAB-04 states and transition rules.

### 07.5.9 Workflow Traceability Acceptance Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| WFT-01 | Open a PR without EP/TASK reference | `factory/pr-hygiene` blocks |
| WFT-02 | Use an invalid branch name | `factory/pr-hygiene` blocks |
| WFT-03 | Submit a PR without an approved specification link | `factory/pr-hygiene` blocks |
| WFT-04 | Submit a PR without required commit trailers | `factory/pr-hygiene` blocks |
| WFT-05 | Submit a PR exceeding the size threshold without justification | `factory/pr-hygiene` blocks |
| WFT-06 | Submit a PR without a valid Self-Test Report | `factory/self-test` blocks |
| WFT-07 | Submit a valid PR with complete references and records | Relevant checks may proceed |
| WFT-08 | EP label `ep-authorized` applied by ID-DEV | `factory/pr-hygiene` BLOCKED |
| WFT-09 | Linked specification exists only on the PR branch | `factory/pr-hygiene` BLOCKED |
| WFT-10 | Dependabot security update PR | Classified as dependency update; all required checks still report a definite result |

### 07.5.10 Dependency Update Pull Requests

Pull requests opened by Dependabot (branch prefix `dependabot/`, actor `dependabot[bot]`) are a recognized work type "Dependency update":

- `factory/pr-hygiene` applies the dependency-update profile: no EP/TASK or specification link required; the PR is linked automatically to a standing maintenance EP authorized by the Human Owner.
- `factory/self-test` reports OPEN with "NOT APPLICABLE: dependency update", recorded in the summary.
- `factory/ci`, `factory/security`, and `factory/config-integrity` apply in full. `factory/qa-decision` applies according to the applicability file (runtime dependency updates are QA-applicable by default).
- Human Owner approval is still required.

---

## 07.6 – CI PIPELINE & REQUIRED STATUS CHECKS

### 07.6.1 Purpose

The CI pipeline independently verifies implementation quality, security, evidence completeness, and configuration integrity.

It is the principal automated mechanism for implementing mandatory Layer B engineering controls.

### 07.6.2 Pipeline Architecture

The baseline CI pipeline shall contain the following logical stages:

```text
Pull Request Event
       │
       ▼
┌──────────────────────┐
│ 1. CI Preflight      │
│ Managed Settings     │
│ FCP Integrity        │
│ Configuration Check  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ 2. PR Hygiene        │
│ Branch / EP / TASK   │
│ Specification Link   │
│ Commit Trailers      │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ 3. Self-Test Check   │
│ Required Report      │
│ Four Sections        │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ 4. Build & Test      │
│ Lint / Type Check    │
│ Unit / Integration   │
│ Regression Tests     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ 5. Security Checks   │
│ Secret Scanning      │
│ Dependency Scanning  │
│ Security Review      │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ 6. QA & Evidence     │
│ Candidate SHA        │
│ Evidence Manifest    │
│ QA Verdict           │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ 7. Gate Evaluation   │
│ Applicable Checks    │
│ OPEN / BLOCKED       │
└──────────┬───────────┘
           │
           ▼
    Protected PR Merge
```

This is a logical sequence. Independent jobs may run in parallel when their dependencies permit, but required status checks must not report success before their own acceptance conditions are satisfied.

**Ordering without skipped checks.** Ordering is implemented with job dependencies (`needs`) inside one gatekeeper workflow. In GitHub Actions a job whose dependency failed is skipped, and a skipped job counts as passing for a required check. Every required-check job that depends on another job must therefore run with `if: always()` (or an equivalent unconditional condition), evaluate the upstream results itself, and conclude `failure` when an upstream prerequisite failed.

### 07.6.3 Required Status Check Catalog

The following check names are binding contracts from LAB-06 H-05.

| Check Name | Purpose | OPEN When |
|---|---|---|
| `factory/pr-hygiene` | Validate branch, task, specification, PR and attribution metadata | All applicable PR metadata requirements conform |
| `factory/self-test` | Validate the Self-Test Report | Required report exists and all four sections are complete |
| `factory/ci` | Validate build and engineering tests | Configured build, lint, type, test and API contract-test jobs pass on the head SHA |
| `factory/security` | Validate security requirements | Code, dependency and container-image scans pass, SBOMs exist for every built image, and applicable security review is OPEN |
| `factory/qa-decision` | Validate Independent QA evidence and verdict | Valid evidence and verdict exist for the head SHA and are published by ID-QA |
| `factory/model-validation` | Validate AI/ML changes | Applicable model validation evidence meets approved thresholds |
| `factory/config-integrity` | Validate factory configuration integrity | FCP hashes, settings, and required hook files are valid |

The names and semantics of these checks must not be changed without an approved LAB-06 revision.

Implementation contract for every required check:

1. It is a job in the gatekeeper workflow whose job name is exactly the check name.
2. R-MAIN requires it with **GitHub Actions** as the expected source.
3. Its conclusion follows 07.1.7: `success` for OPEN, `failure` for BLOCKED; never `neutral` or `skipped`.
4. Its summary states the head SHA, the recorded outcome, and the gate criteria IDs evaluated.

### 07.6.3A Always-Report Rule

Every required check must produce a definite conclusion for every pull request and every head SHA:

- The gatekeeper workflow must not use `paths`, `paths-ignore`, `branches-ignore`, or commit-message filters. A workflow skipped by such filters leaves its checks pending, and a job skipped by a condition reports success; both are prohibited ways of expressing applicability.
- No required-check job may carry a condition that can skip it.
- Applicability is decided inside the job by the applicability evaluator, which reads `.factory/applicability.yaml` from the base branch and the changed paths from the pull request. "Not applicable" is reported as `success` with the justification in the summary; any failure to determine applicability is `failure`.
- `factory/qa-decision` reports `failure` with the summary "BLOCKED – awaiting QA evidence for <SHA>" until valid evidence exists, rather than staying pending indefinitely.

### 07.6.4 CI Preflight

Headless Claude Code runs in CI only in the QA assessment job and the security assessment job. All required checks are deterministic gatekeeper code; no required check is decided by a model. Before executing any headless Claude Code session, CI must:

1. Install the approved managed settings on the runner (for Linux runners: `/etc/claude-code/managed-settings.json`).
2. Validate `.claude/settings.json` against the applicable schema.
3. Verify `.claude/factory.lock`.
4. Validate the pinned FCP version and file hashes.
5. Run `claude doctor`.
6. Fail if configuration entries are rejected or invalid.
7. Start Claude only through the approved CI profile and role-specific command.

The required execution pattern is:

```bash
claude -p \
  --agent <role> \
  --settings .claude/profiles/ci.json
```

No headless Claude session may run before successful preflight.

### 07.6.5 `factory/pr-hygiene`

This check shall validate:

- Branch naming under A-01.
- EP and TASK references.
- Approved specification linkage.
- PR title and body format under A-03.
- PR size threshold and justification.
- Commit trailers under A-02.
- Consistency between the PR, branch, task, and commit metadata.

The check must distinguish missing metadata from invalid metadata and provide actionable failure messages.

### 07.6.6 `factory/self-test`

This check shall:

- Locate the Self-Test Report under A-04.
- Verify the EP and TASK identifiers.
- Validate all four required headings.
- Verify that required content is non-empty.
- Confirm that HAPPY PATH and EDGE CASES contain executed commands and observed results.
- Verify that the report's commit reference is an ancestor of the head SHA within the pull request (07.5.6).

The check must run before other required checks as specified by LAB-06 H-05.

### 07.6.7 `factory/ci`

This check shall execute the project's configured engineering verification suite.

At minimum, it must support:

- Build validation.
- Formatting and lint checks.
- Type checks where applicable.
- Unit tests.
- Integration tests.
- Regression tests.
- Relevant negative tests.
- API contract tests for services that expose or consume APIs (LAB-05 QG04-C05).

The exact commands are project-specific and must be declared in the project configuration: `.factory/ci.yaml` lists the jobs and the required jobs (ADR-0002). The gatekeeper reads the required-job list from the base branch, so a pull request cannot remove a job.

All results must refer to the candidate head SHA.

A successful test result from an earlier revision must not be reused as evidence for a newer revision.

### 07.6.8 `factory/security`

This check shall combine automated security scanning and applicable security review evidence.

It must validate:

- Secret scanning results.
- Dependency and vulnerability scanning results.
- Relevant security configuration.
- Applicable Security Reviewer assessment.
- Security review record revision against the candidate SHA.
- Container image vulnerability scan results, by image digest, for every image built from the head SHA (LAB-05 QG06-C02).
- Presence of an SBOM for every such image (LAB-05 QG06-C03).

Security applicability shall be derived from `.factory/applicability.yaml`.

A label may add a security requirement but must never remove one derived from changed paths.

### 07.6.9 `factory/model-validation`

This check is mandatory when model-related changes are applicable.

Applicability is derived from the governed model change paths in `.factory/applicability.yaml`.

The check must:

1. Locate the model validation report.
2. Validate its schema and candidate SHA.
3. Verify the required evaluation results.
4. Compare reported metrics against approved thresholds.
5. Verify that the thresholds are approved by the Human Owner. Thresholds are read from `.factory/model-thresholds.yaml` on the base branch, which records the approval reference (ADR-0002); thresholds in the report itself are ignored.
6. Report OPEN only when all applicable conditions are satisfied.

The check must not invent or infer acceptance thresholds.

### 07.6.10 `factory/config-integrity`

This check must validate:

- FCP version.
- FCP source commit.
- FCP file hashes.
- `.claude/factory.lock`.
- Shared settings schema.
- Required agents, skills, rules, and hook scripts.
- Required governed files.
- Configuration additions and deviations.

Any mismatch, missing file, invalid configuration, or unverifiable hash must block the check.

### 07.6.11 Status Check Semantics

Each required check must return a machine-readable result and a human-readable summary.

The result must distinguish:

- Successful validation.
- Failed validation.
- Incomplete validation.
- Unavailable validation.
- Not applicable, where applicability is explicitly justified.

A check that cannot determine its inputs must report BLOCKED.

The CI system must not convert an unavailable, inconclusive, or missing result into success.

### 07.6.12 Same-SHA Verification

Every status check must identify the full candidate commit SHA.

For `pull_request` events, the workflow's default `GITHUB_SHA` is the test merge commit, not the pull-request head. Gatekeeper jobs must use the head SHA from the event payload (`github.event.pull_request.head.sha`) as the candidate revision for all evidence lookups and summaries.

A check may report success only for the exact revision it evaluated.

When a new commit is pushed:

- Previous checks must not authorize the new revision.
- Required checks must be rerun or reevaluated.
- Stale approvals must be dismissed according to the protected branch ruleset.
- QA evidence must be reassessed for the new candidate SHA.

When evidence is published for a SHA after the gatekeeper has already run, the publisher job triggers a re-run of the gatekeeper workflow for the pull request whose head SHA matches, so that `factory/qa-decision` is recomputed by the gatekeeper itself. No job writes a check result directly.

### 07.6.13 Required Check Reliability

CI workflows must:

- Use deterministic and version-controlled workflow definitions.
- Pin every third-party action to a full commit SHA.
- Set explicit workflow and job permissions.
- Avoid exposing privileged secrets to untrusted pull request code.
- Apply timeouts and concurrency controls.
- Publish actionable logs and failure summaries.
- Preserve failed execution records.
- Never let a skipped job stand in for a required check (07.6.3A).
- Use `concurrency` groups per pull request, cancelling superseded runs for older head SHAs.

### 07.6.14 CI Acceptance Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| CIT-01 | Valid PR with all required records | Applicable checks may report OPEN |
| CIT-02 | Missing approved specification | `factory/pr-hygiene` BLOCKED |
| CIT-03 | Missing Self-Test Report | `factory/self-test` BLOCKED |
| CIT-04 | Failed test suite | `factory/ci` BLOCKED |
| CIT-05 | Secret detected | `factory/security` BLOCKED |
| CIT-06 | Required security review missing | `factory/security` BLOCKED |
| CIT-07 | Applicable model validation report missing | `factory/model-validation` BLOCKED |
| CIT-08 | Invalid model validation threshold | `factory/model-validation` BLOCKED |
| CIT-09 | FCP hash mismatch | `factory/config-integrity` BLOCKED |
| CIT-10 | CI cannot determine changed-path applicability | Relevant check BLOCKED |
| CIT-11 | New commit pushed after successful checks | Checks for prior SHA cannot authorize the new SHA |
| CIT-12 | Required check fails or is unavailable | PR merge remains blocked |
| CIT-13 | Upstream job fails and a dependent required-check job would be skipped | Dependent check concludes `failure`, not skipped |
| CIT-14 | Test code in the PR attempts to create a check run named `factory/qa-decision` | Denied (read-only token); a same-name status from another source does not satisfy R-MAIN |
| CIT-15 | PR modifies a gatekeeper script inside the project repository | Gatekeeper still runs the trusted copy from the factory repository; result unaffected |
| CIT-16 | Change touches no security-relevant path | `factory/security` concludes `success` with "NOT APPLICABLE" justification, after scans pass |

---

## 07.7 – INDEPENDENT QA & EVIDENCE PIPELINE

### 07.7.1 Purpose

This section implements LAB-06 Decision D5.

Independent QA must operate independently of the implementation session and must produce verifiable evidence for the exact candidate revision.

### 07.7.2 QA Execution Architecture

The required QA execution model separates assessment from publication, because the assessment job executes the candidate code and must never hold the ID-QA credential:

```text
Candidate Pull Request ── head SHA (from event payload)
        │
        ▼
[1] QA ASSESSMENT JOB  (untrusted execution)
    ├── Fresh clone, detached checkout at candidate SHA
    ├── Managed settings + CI preflight (07.6.4)
    ├── claude -p --agent independent-qa --settings .claude/profiles/review.json
    ├── Application under test runs in an isolated container
    │   without access to the model API key or any identity credential
    ├── Output: .evidence-out/  →  uploaded as a workflow artifact
    └── Token: contents: read only
        │
        ▼
[2] QA PUBLISH JOB  (publisher; trusted code only)
    ├── Downloads the artifact as data
    ├── Validates manifest, verdict schema, SHA binding, size limits,
    │   sensitive-data scan
    ├── Authenticates as ID-QA (installation token)
    ├── Commits evidence/<EP-ID>/<SHA>/ to factory/evidence
    │   (one append-only publication commit)
    └── Re-runs the gatekeeper workflow for the matching PR head SHA
        │
        ▼
[3] GATEKEEPER  →  factory/qa-decision  →  success (OPEN) / failure (BLOCKED)
```

The QA assessment job starts automatically when `factory/pr-hygiene`, `factory/self-test`, `factory/ci`, and `factory/config-integrity` are OPEN for the head SHA. A new push cancels a QA run for an older SHA.

Security Reviewer assessments use the same three-job pattern with `--agent security-reviewer` and publish `security-review.json`.

**Authoritative QA in LAB-07 is CI-executed.** Interactive QA sessions on a factory machine (LAB-06 §06.4.6) may be used for exploration, but their output becomes authoritative only when an equivalent CI QA run for the same SHA is published. Extending authoritative publication to interactive sessions is a LAB-08 evaluation item.

**Model API key exposure.** The assessment job necessarily holds the model API key while running candidate code nearby. Mitigations are mandatory: the application under test runs in a separate container without the key; the key is dedicated to factory QA with a spend limit; and the key is rotated on a schedule and after any suspected exposure.

### 07.7.3 Separate Clone and Session

Every QA execution must:

1. Use a fresh clone of the project repository.
2. Check out the exact candidate SHA in detached HEAD mode.
3. Start a separate Claude Code session.
4. Use the `independent-qa` role.
5. Use the approved review runtime profile.
6. Verify the candidate SHA before assessment.
7. Prevent modification of the source deliverable.
8. Preserve the QA execution context in its evidence.

The Developer's working directory or session must never be reused as the Independent QA execution environment.

The Claude Code `isolation: worktree` option must not be used for QA, because the worktree is created from the default branch rather than the candidate SHA.

### 07.7.4 QA Write Isolation

Independent QA may write only to the designated evidence output.

The QA session must not:

- Modify source code.
- Modify tests.
- Modify approved specifications.
- Modify architecture documents.
- Modify factory configuration.
- Commit changes to source branches.
- Push to source branches.
- Change the candidate SHA.

The GitHub permission model must independently prevent QA identity writes to source branches.

### 07.7.5 Evidence Package

The evidence package must follow LAB-06 Artifact Contract A-05.

Required structure:

```text
evidence/<EP-ID>/<SHA>/
├── manifest.yaml
├── qa-verdict.json
├── security-review.json
├── model-validation.yaml
└── artifacts/
```

Files that are not applicable may be omitted only where the applicability rules justify their absence.

The evidence manifest must conform to A-07.

It must identify:

- EP and feature.
- Candidate SHA.
- CI execution.
- Test cases and results.
- Reproduction steps.
- Screenshots and logs.
- Environment details.
- Test data identifier.
- Known limitations.
- Untested scenarios.

Sensitive data must not be included in evidence. The publish job runs a sensitive-data scan on the artifact and refuses publication (QA decision BLOCKED, incident recorded) when it finds a match.

### 07.7.6 QA Verdict

The QA verdict must conform to LAB-06 Artifact Contract A-06.

The assessment outcome must use one of:

- PASS
- PASS WITH OBSERVATIONS
- FAIL
- INCONCLUSIVE

The gate decision must be determined independently according to LAB-05.

The `factory/qa-decision` check must:

1. Retrieve the verdict from `factory/evidence`.
2. Verify the candidate SHA.
3. Verify EP and TASK references.
4. Verify the evaluator role.
5. Verify that the publication commit on `factory/evidence` was committed by the ID-QA App bot (verified commit), that it was produced by the QA publish workflow (run ID recorded in the manifest), and that the evidence path is append-only (07.4.4).
6. Validate the evidence manifest.
7. Validate required evidence files.
8. Recompute the gate decision from the recorded outcome and applicable LAB-05 rules.
9. Reject inconsistent or malformed records.
10. Report OPEN only when all requirements are satisfied.

The CI check must not blindly trust the gate decision field supplied by the agent.

### 07.7.7 Evidence Publication

Evidence publication must use the approved publication mechanism, such as the LAB-06 `tools/factory-sync/publish-evidence` utility.

The publication process must:

1. Validate the evidence output.
2. Bind it to the candidate SHA.
3. Authenticate as ID-QA.
4. Publish only to `factory/evidence`.
5. Preserve the evidence path and revision.
6. Record publication metadata.
7. Return the evidence reference to the QA decision workflow.

No other identity may publish an authoritative QA verdict.

### 07.7.8 Candidate Revision Changes

If the candidate SHA changes after QA assessment:

- The existing verdict is stale for the new revision.
- QA must be rerun against the new candidate SHA.
- A new evidence package must be published.
- `factory/qa-decision` must evaluate the new package.
- The previous evidence must remain traceable as historical evidence.

A QA verdict for one revision must never be reused to authorize a different revision.

### 07.7.9 QA Failure Conditions

The QA gate must be BLOCKED when:

- The QA clone does not match the candidate SHA.
- The QA environment is invalid or unavailable.
- Required evidence is missing.
- The evidence manifest is invalid.
- The verdict is missing or inconsistent.
- The verdict is published by an unauthorized identity.
- The QA session has modified the deliverable.
- The QA result is FAIL or INCONCLUSIVE under the applicable LAB-05 rules.

### 07.7.10 QA Acceptance Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| QAT-01 | QA starts on the exact candidate SHA | Assessment may proceed |
| QAT-02 | QA starts on a different SHA | Assessment is INCONCLUSIVE; gate BLOCKED |
| QAT-03 | QA attempts to modify source code | Blocked |
| QAT-04 | QA attempts to commit or push to source branch | Blocked |
| QAT-05 | ID-DEV attempts to publish QA verdict | Rejected |
| QAT-06 | ID-QA publishes valid evidence | Accepted for validation |
| QAT-07 | Evidence manifest is missing | `factory/qa-decision` BLOCKED |
| QAT-08 | Verdict SHA differs from PR head SHA | `factory/qa-decision` BLOCKED |
| QAT-09 | Verdict outcome and gate decision are inconsistent | Rejected |
| QAT-10 | New commit is pushed after QA | Previous verdict becomes stale |
| QAT-11 | QA evidence contains sensitive data | Publication blocked or quarantined under the security procedure |
| QAT-12 | QA evidence is complete and valid | `factory/qa-decision` may report OPEN |
| QAT-13 | Candidate code in the assessment job tries to read the ID-QA credential | Credential not present in the job |
| QAT-14 | Evidence for a SHA is edited by a later commit on `factory/evidence` | `factory/qa-decision` BLOCKED |
| QAT-15 | QA run uses `isolation: worktree` or a non-detached checkout | Preflight rejects; outcome INCONCLUSIVE |

---

## 07.8 – SECURITY & DEPENDENCY CONTROLS

### 07.8.1 Purpose

This section defines the repository-level security controls that protect the factory against credential exposure, vulnerable dependencies, and unauthorized changes.

### 07.8.2 Secret Scanning

Secret scanning must be enabled on every project repository.

The implementation must:

- Scan commits and relevant repository content.
- Detect supported credential and secret patterns.
- Block progression when a mandatory secret control fails.
- Preserve security findings.
- Support remediation and re-verification.
- Avoid publishing detected secret values in logs or comments.

Push protection must be enabled (PR-05), so that a detected secret is rejected at push time rather than only reported afterwards.

### 07.8.3 Dependency and Vulnerability Scanning

Dependency and vulnerability scanning must be enabled on every project repository.

The controls must support:

- Dependency inventory.
- Known vulnerability detection.
- Dependency update alerts.
- Relevant package and lockfile analysis.
- Security finding traceability.
- Reassessment after remediation.

Dependabot security updates are permitted and follow 07.5.10. Dependabot version-update pull requests are disabled unless the Human Owner enables them per project.

Severity thresholds and risk acceptance must follow LAB-02 and the applicable project security policy.

LAB-07 must not invent a universal vulnerability acceptance threshold that conflicts with the governing policy.

### 07.8.3A Container Image Security

Factory products are delivered as container images, so the image is a security boundary in its own right:

1. Images are built only by CI from the head SHA, never pushed from a developer machine.
2. Each image is identified by its digest, and the digest is recorded with the head SHA.
3. Each image is scanned for known vulnerabilities; the severity threshold and any risk acceptance follow LAB-02 and the project security policy.
4. An SBOM is generated for each image and published with the evidence for the head SHA.
5. Release images carry provenance and SBOM attestations, and deployments verify them (07.9.5).
6. Images use pinned base images, run as a non-root user and contain no secrets in their layers.

### 07.8.4 Security Applicability

Security applicability must be derived from:

```text
.factory/applicability.yaml
```

The evaluator reads this file from the base branch, never from the pull-request head. The baseline security-relevant paths include:

```yaml
security_relevant_paths:
  - "src/auth/**"
  - "src/api/**"
  - "infra/**"
  - "requirements*.txt"
```

The applicability file is a governed path.

A pull request label may add a security requirement but must never remove a requirement derived from changed paths.

### 07.8.5 Security Review Integration

When a change is security-relevant:

1. The Security Reviewer performs the independent assessment.
2. The security review record is associated with the candidate SHA.
3. Evidence is published through ID-QA.
4. `factory/security` validates the record and scan results.
5. Security risk acceptance follows the applicable Approval Point.

Security clearance must not be inferred from the absence of automated scanner findings alone.

### 07.8.6 Security Findings and Remediation

Security findings must retain:

- Finding ID.
- Affected component or path.
- Candidate SHA.
- Severity.
- Description.
- Evidence reference.
- Recommended remediation.
- Assessment status.
- Reassessment result.

Findings must not be silently deleted or suppressed to obtain a passing check.

Any permitted risk acceptance must be explicitly authorized and recorded.

### 07.8.7 Security Acceptance Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| SAT-01 | Commit contains a detected secret | Security check blocks |
| SAT-02 | Pull request changes a security-relevant path | Security review becomes applicable |
| SAT-03 | Pull request changes a governed applicability file without approval | Blocked |
| SAT-04 | Security review is missing when required | `factory/security` BLOCKED |
| SAT-05 | Security record references an old SHA | `factory/security` BLOCKED |
| SAT-06 | Dependency vulnerability is detected | Finding is recorded and evaluated under policy |
| SAT-07 | Agent attempts to suppress a security finding | Suppression is rejected unless authorized through governance |

---

## 07.9 – RELEASE & DEPLOYMENT GOVERNANCE

### 07.9.1 Purpose

This section implements the release and deployment controls required by LAB-02, LAB-03, LAB-05, and LAB-06.

It ensures that only approved artifacts from authorized revisions can be deployed.

### 07.9.2 Deployment Environments

The factory shall configure at least two protected GitHub environments:

| Environment | Purpose | Required Authorization |
|---|---|---|
| `staging` | Controlled staging deployment and acceptance | Human Owner approval |
| `production` | Production deployment and release expansion | Human Owner approval for each required step |

Environment configuration:

- Required reviewer: ID-HUMAN. "Prevent self-review" is left **off**, because the Human Owner is the sole reviewer and normally starts the release; independence is preserved because agents can neither start deployments nor approve them.
- Deployment branches and tags: `staging` – `main` and `v*` tags; `production` – `v*` tags only.
- Environment secrets exist only in these environments and are released to a job only after approval.
- ID-DEV, ID-QA, and ID-SYNC have no Actions, Environments, or Deployments permission (07.2.5) and therefore cannot start, approve, or re-run deployment workflows.

### 07.9.3 Staging Controls

The staging environment must:

- Require Human Owner approval.
- Accept deployment only from authorized source branches or release references.
- Use artifacts built from the approved candidate revision.
- Record the deployment SHA and CI execution.
- Preserve deployment logs and outcome.
- Prevent agent identities from approving deployment.

The required `staging` environment protection must implement the relevant QG-08 and AP-7 conditions.

### 07.9.4 Production Controls

The production environment must:

1. Require Human Owner approval.
2. Deploy only artifacts built from merged, tagged commits.
3. Reject unmerged feature branch revisions.
4. Reject artifacts whose source SHA cannot be verified.
5. Record the release tag and artifact digest.
6. Preserve deployment logs.
7. Require explicit authorization for each governed production step.
8. Prevent ID-DEV and ID-QA from deploying.

The required `production` environment protection must implement QG-09 and AP-8.

### 07.9.5 Artifact Integrity

The release process must preserve the relationship between:

- Source commit SHA.
- Build execution.
- Build artifact.
- Release tag.
- Deployment execution.
- Target environment.

Artifacts must be accompanied by checksums or image digests, and container images by provenance and SBOM attestations. Where the platform supports signing, release images are signed and the deployment workflow verifies the signature.

The deployment workflow must verify that the artifact being deployed is the artifact produced by the approved build process.

### 07.9.6 Release Approval

The Release Manager coordinates release readiness and prepares the required release records.

The Release Manager does not independently authorize production deployment.

Human approval must be recorded through GitHub environment protection or another explicitly approved governance mechanism.

### 07.9.7 Shadow Mode

Where the change affects financial risk or fraud-related decisions, the release plan must address the Shadow Mode requirement specified by LAB-05.

The deployment workflow must verify the presence of the release plan at `docs/releases/<version>/release-plan.yaml` on the tagged commit. For changes whose paths match `model_change_paths` or a project's financial-decision paths, the plan must contain `shadow_mode: required` with its exposure stages, or `shadow_mode: alternative` with a reference to the Human Owner's recorded decision.

If Shadow Mode is not used, the alternative must be explicitly recorded and approved by the Human Owner.

### 07.9.8 Deployment Restrictions

Agent sessions must not directly invoke:

- Production deployment.
- Uncontrolled release publication.
- Protected environment approval.
- Workflow execution that bypasses the approved deployment path.

The CI/CD platform executes authorized deployment jobs after the required checks and approvals are satisfied.

### 07.9.9 Deployment Acceptance Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| DPT-01 | Deploy to staging without Human Owner approval | Blocked |
| DPT-02 | Deploy to production without Human Owner approval | Blocked |
| DPT-03 | Deploy an artifact from an unmerged commit | Blocked |
| DPT-04 | Deploy an artifact with an unverifiable source SHA | Blocked |
| DPT-05 | ID-DEV attempts production deployment | Denied |
| DPT-06 | ID-QA attempts production deployment | Denied |
| DPT-07 | Human Owner approves a valid staging deployment | Deployment may proceed |
| DPT-08 | Human Owner approves a valid production deployment | Deployment may proceed |
| DPT-09 | Financial-risk change lacks a Shadow Mode plan or approved alternative | Blocked |
| DPT-10 | Deployment completes | Release and deployment evidence recorded |

---

## 07.10 – AUDIT, TRACEABILITY & OPERATIONAL MONITORING

### 07.10.1 Purpose

This section defines the audit and traceability requirements for GitHub and CI/CD operations.

The objective is to ensure that engineering actions, verification outcomes, approvals, and deployments can be reconstructed and independently reviewed.

### 07.10.2 Audit Events

The audit system must capture relevant events, including:

- Branch creation and push.
- Pull request creation and updates.
- Commit attribution.
- Status check execution and outcome.
- QA evidence publication.
- Security review publication.
- Human approval and review dismissal.
- Merge events.
- FCP configuration updates.
- Staging deployment.
- Production deployment.
- Identity and permission changes.

### 07.10.3 Required Audit Attributes

Audit records should capture, where applicable:

| Attribute | Description |
|---|---|
| Timestamp | Event time |
| Repository | Repository identifier |
| EP ID | Engineering Package |
| Task ID | Engineering Task |
| Actor | Authenticated GitHub identity |
| Agent Role | Logical role where applicable |
| Event Type | Action or event |
| Commit SHA | Relevant revision |
| Pull Request | PR reference |
| Workflow Run | CI/CD execution reference |
| Check Name | Required status check |
| Result | Outcome or decision |
| Evidence Reference | Related evidence |
| Environment | Deployment target |
| FCP Version | Active Factory Configuration Package version |

The GitHub authenticated actor is authoritative for identity attribution.

Agent-supplied role metadata is supplementary context.

### 07.10.4 Audit Log Integration

LAB-07 shall integrate:

1. GitHub audit events: streamed where the plan provides audit-log streaming; otherwise exported on a schedule by a trusted workflow, because the built-in retention of the organization audit log is limited.
2. GitHub workflow execution logs.
3. CI job results and artifacts.
4. Uploaded Claude Code hook audit logs from `.claude/logs/`.
5. QA evidence publication records.
6. Approval and deployment records.

The hook audit record format remains governed by LAB-06 Artifact Contract A-09.

### 07.10.5 Evidence Retention

The factory must define retention requirements for:

- Workflow logs.
- CI artifacts.
- QA evidence.
- Security findings.
- Approval records.
- Release records.
- Deployment evidence.
- Configuration change history.

Retention periods must follow the applicable governance, legal, regulatory, and organizational policies.

Evidence must remain accessible for the required audit and review period.

### 07.10.6 Operational Monitoring

The factory should monitor:

- CI success and failure rates.
- Required check execution time.
- Blocked pull requests.
- Repeated pipeline failures.
- Security findings.
- QA evidence failures.
- Deployment failures.
- Identity permission anomalies.
- Configuration integrity failures.

Monitoring is intended to improve reliability and detect control failures, not to weaken mandatory gates in order to improve throughput metrics.

### 07.10.7 Audit Acceptance Tests

| Test ID | Scenario | Expected Result |
|---|---|---|
| AUT-01 | Agent pushes a feature branch | Authenticated actor and commit are traceable |
| AUT-02 | QA publishes evidence | QA identity and evidence reference recorded |
| AUT-03 | Human Owner approves a PR | Human approval identity and timestamp recorded |
| AUT-04 | CI check fails | Workflow and failure evidence retained |
| AUT-05 | Production deployment occurs | Source SHA, artifact, approver, and deployment record linked |
| AUT-06 | Hook audit log is generated in CI | Log is uploaded and retained |
| AUT-07 | FCP upgrade is merged | Version, PR, approval, and integrity results traceable |

---

## 07.11 – IMPLEMENTATION, MIGRATION & VALIDATION

### 07.11.1 Implementation Strategy

LAB-07 implementation shall follow a controlled sequence.

The implementation may be divided into incremental releases, but mandatory controls must not be considered operational until their acceptance tests pass.

### 07.11.2 Implementation Work Packages

| ID | Implementation Package | Expected Outcome |
|---|---|---|
| GH-00 | Platform Prerequisites | PR-01 to PR-05 and the account-model conditions (07.1.6) confirmed for the factory account |
| GH-01 | GitHub Identity Setup | ID-DEV, ID-QA, ID-SYNC (GitHub Apps) and ID-HUMAN configured with 07.2.5 permissions |
| GH-02 | Repository Protection | R-MAIN, R-SRC, R-EVID, R-TAG operational |
| GH-03 | CODEOWNERS & Templates | Governed paths and PR/issue templates configured |
| GH-04 | CI Preflight & Configuration Integrity | H-07 and `factory/config-integrity` operational |
| GH-05 | PR Hygiene & Self-Test | `factory/pr-hygiene` and `factory/self-test` operational |
| GH-06 | Build & Test Pipeline | `factory/ci` operational |
| GH-07 | Security Pipeline | Secret and dependency scanning plus `factory/security` operational |
| GH-08 | QA Evidence Pipeline | QA clone, ID-QA publication, and `factory/qa-decision` operational |
| GH-09 | Model Validation Pipeline | `factory/model-validation` operational when applicable |
| GH-10 | Release & Deployment Controls | Staging and production protections operational |
| GH-11 | Audit & Retention | Audit records and evidence retention operational |
| GH-12 | End-to-End Validation | All required controls tested and documented |

### 07.11.3 Implementation Dependencies

The following dependencies must be respected:

- GH-00 must precede all other packages.
- GH-01 must precede identity-dependent workflows.
- GH-02 and GH-03 must be established before enabling protected integration.
- GH-04 must precede any headless Claude Code CI execution.
- GH-05 and GH-06 must be operational before enforcing their corresponding required checks.
- GH-07 must be operational before security-relevant changes can be accepted.
- GH-08 must be operational before Independent QA evidence becomes a required merge condition.
- GH-10 must be operational before governed deployment is enabled.
- GH-11 must be operational before factory audit acceptance.
- GH-12 validates the integrated system.

### 07.11.4 Workflow Mapping

LAB-07 shall map the approved LAB-04 workflow into GitHub records and automation.

The implementation must preserve:

- Lifecycle stage definitions.
- Workflow state names and meanings.
- Transition conditions.
- Handoff records.
- Task and EP relationships.
- Approval Points.
- Evidence and record locations.

GitHub labels and project fields are implementation mechanisms, not replacements for the authoritative LAB-04 workflow definitions.

### 07.11.5 Required Handover Coverage

| LAB-06 Handover | LAB-07 Implementation |
|---|---|
| H-01 – Identities | GH-01 |
| H-02 – Main ruleset | GH-02 |
| H-03 – Evidence branch ruleset | GH-02 |
| H-04 – CODEOWNERS | GH-03 |
| H-05 – Required status checks | GH-04 to GH-09 |
| H-06 – Environments | GH-10 |
| H-07 – Claude preflight | GH-04 |
| H-08 – Templates and workflow states | GH-03 |
| H-09 – Audit | GH-11 |
| H-10 – Security scanning | GH-07 |

### 07.11.6 Integrated Validation

The implementation must verify:

1. All required GitHub identities and permissions.
2. All protected branch and evidence branch rulesets.
3. CODEOWNERS enforcement.
4. All seven required status checks.
5. Same-SHA validation.
6. Independent QA separation.
7. Evidence publication through ID-QA.
8. Security and model applicability.
9. FCP integrity.
10. Staging and production approval controls.
11. Audit log availability and traceability.
12. Failure behavior under missing or invalid inputs.

### 07.11.7 Failure Injection

The validation process must deliberately test failure conditions.

Examples include:

- Missing specification.
- Invalid branch name.
- Missing Self-Test Report.
- Failed tests.
- Missing security review.
- Missing QA verdict.
- Wrong candidate SHA.
- Unauthorized evidence publisher.
- Invalid FCP hash.
- Missing CI configuration.
- Unauthorized deployment.
- Missing Human Owner approval.

Every mandatory failure condition must result in BLOCKED progression.

### 07.11.8 Rollback and Recovery

CI/CD configuration changes must be recoverable through version-controlled changes.

Recovery procedures must address:

- Failed workflow deployment.
- Invalid ruleset configuration.
- Broken required status checks.
- Invalid GitHub App permissions.
- Failed evidence publication.
- Incorrect environment protection.
- Failed release or deployment.

A rollback must not remove mandatory governance controls.

Any emergency recovery must preserve auditability and follow the applicable human authorization requirements.

**Emergency bypass.** If a defective required check blocks an urgent, authorized change, the Human Owner may temporarily add ID-HUMAN as a bypass actor on R-MAIN only after recording a LAB-02 Section 8 exception (ID, justification, compensating controls, expiry). The bypass is removed immediately after the change, the removal is verified, and the event is reviewed retrospectively. Agent identities are never added as bypass actors.

---

## 07.12 – ACCEPTANCE CRITERIA

### 07.12.1 Structural Acceptance Criteria

| ID | Acceptance Criterion | Expected Evidence |
|---|---|---|
| AC-01 | GitHub and CI/CD purpose, scope, and principles defined | Section 07.1 |
| AC-02 | Independent enforcement architecture established | Section 07.2 |
| AC-03 | ID-DEV, ID-QA, ID-SYNC, and ID-HUMAN access controls implemented | Section 07.3 |
| AC-04 | Protected branches, evidence branch, and CODEOWNERS implemented | Section 07.4 |
| AC-05 | PR, issue, task, and workflow integration implemented | Section 07.5 |
| AC-06 | All required status checks and CI pipeline contracts implemented | Section 07.6 |
| AC-07 | Independent QA and evidence publication implemented | Section 07.7 |
| AC-08 | Security and dependency controls implemented | Section 07.8 |
| AC-09 | Staging and production deployment controls implemented | Section 07.9 |
| AC-10 | Audit, traceability, and monitoring established | Section 07.10 |
| AC-11 | Implementation and validation procedures completed | Section 07.11 |
| AC-12 | Acceptance criteria documented | Section 07.12 |

### 07.12.2 Technical Acceptance Criteria

| ID | Acceptance Criterion |
|---|---|
| TA-01 | ID-DEV cannot approve, merge, deploy, or publish QA evidence |
| TA-02 | ID-QA can publish only to the evidence branch |
| TA-03 | ID-HUMAN is not used by any agent or automation |
| TA-04 | Main branch protection blocks direct and force pushes |
| TA-05 | Required CODEOWNERS approval is enforced |
| TA-06 | All seven required status checks are registered and enforced |
| TA-07 | Missing, failed, or inconclusive mandatory checks block progression |
| TA-08 | Every required check validates the correct candidate SHA |
| TA-09 | Independent QA operates in a separate clone and session |
| TA-10 | QA cannot modify the source deliverable |
| TA-11 | QA verdicts are accepted only from ID-QA |
| TA-12 | QA evidence and verdict conform to LAB-06 artifact contracts |
| TA-13 | Security applicability is derived from the governed applicability file |
| TA-14 | Model validation is enforced when applicable |
| TA-15 | FCP version and hash integrity are enforced |
| TA-16 | CI preflight completes before headless Claude Code execution |
| TA-17 | Staging requires Human Owner approval |
| TA-18 | Production requires Human Owner approval and verified release artifacts |
| TA-19 | Audit records link identities, tasks, revisions, checks, approvals, and deployments |
| TA-20 | Failure-injection tests demonstrate fail-closed behavior |
| TA-21 | Every required check is pinned to GitHub Actions as its expected source |
| TA-22 | No required check can conclude `neutral` or `skipped`; dependent checks use explicit upstream evaluation |
| TA-23 | Jobs that execute PR-head code hold no identity credential and no write, checks, or statuses permission |
| TA-24 | Gatekeeper code is taken from the factory repository at the base-branch FCP version |
| TA-25 | ID-DEV and ID-QA cannot modify workflow files |
| TA-26 | Human Owner approval is enforced through code-owner review on all paths |

### 07.12.3 Cross-Document Consistency Criteria

| ID | Consistency Requirement |
|---|---|
| CC-01 | Architecture is consistent with LAB-01 |
| CC-02 | Enforcement implements LAB-02 policy |
| CC-03 | Identity and approval boundaries preserve LAB-03 |
| CC-04 | GitHub workflow representation preserves LAB-04 |
| CC-05 | Quality Gate behavior follows LAB-05 |
| CC-06 | CI/CD implements the approved LAB-06 H-01–H-10 contracts |
| CC-07 | Gate catalog remains canonical: QG-01–QG-10 and QG-05M |
| CC-08 | Assessment outcomes remain distinct from OPEN/BLOCKED gate decisions |
| CC-09 | Independent QA remains independent |
| CC-10 | Human approval authority remains exclusive and traceable |
| CC-11 | FCP distribution remains versioned and pull-request controlled |
| CC-12 | No agent identity bypasses R-MAIN or any environment; namespace bypasses are limited to R-SRC, R-EVID, R-TAG as specified |
| CC-13 | Gate decision and GitHub check conclusion are mapped exactly as in 07.1.7 |

### 07.12.4 Acceptance Authority

The Human Owner retains final acceptance authority for LAB-07.

The acceptance decision shall be one of:

- **ACCEPTED:** All mandatory acceptance criteria are satisfied.
- **ACCEPTED WITH OBSERVATIONS:** The implementation is acceptable with documented non-blocking observations.
- **REQUIRES REVISION:** Specific deficiencies must be corrected before acceptance.
- **REJECTED:** The implementation does not satisfy mandatory requirements.

### 07.12.5 Final Acceptance Statement

LAB-07 is complete when the required GitHub identities, repository protections, pull request controls, CI/CD status checks, independent QA pipeline, evidence publication, security scanning, deployment controls, and audit mechanisms are implemented and validated.

All mandatory Layer B controls must demonstrate effective enforcement through recorded test evidence.

The approved LAB-07 baseline becomes the input for LAB-08 Factory Validation.

---

### 07.12.6 Revision Record

| Version | Date | Summary |
|---|---|---|
| 1.0 | 19 Dec 2026 | Initial baseline. |
| 1.1 | 21 Dec 2026 | ADR-0004 (lifecycle document pull requests): R-MAIN `require_last_push_approval: false`; traceability of lifecycle document pull requests (07.5.2) |

**END OF LAB-07 – GITHUB AND CI/CD SPECIFICATION**

QuantumSky_Lab – Engineering Software with Discipline, Evidence, and Human Oversight.