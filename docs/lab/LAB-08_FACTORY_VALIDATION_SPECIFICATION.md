# LAB-08 – FACTORY VALIDATION SPECIFICATION

**Document Type:** Engineering Factory Validation Specification  
**Document ID:** LAB-08  
**Version:** 1.0  
**Status:** BASELINE SPECIFICATION FOR APPROVAL – validation execution pending  
**Owner:** QuangAPL (Human Owner)  
**Repository:** QuantumSky_Lab  
**Date:** 19 December 2026  
**Predecessors:** LAB-01, LAB-02, LAB-03, LAB-04, LAB-05, LAB-06, LAB-07  
**Next Work Package:** LAB-09 – Project Onboarding  
**Language:** English

---

## 08.1 – FACTORY VALIDATION CHARTER

### 08.1.1 Purpose

LAB-08 defines how to validate that QuantumSky_Lab has been correctly implemented and can operate as a governed, secure, evidence-driven AI Engineering Factory.

It verifies that:

1. The factory architecture and governance baseline are implemented consistently.
2. The engineering organization and role boundaries are preserved in actual operation.
3. The standard engineering workflow can be executed without bypassing mandatory stages or controls.
4. Quality Gates are evaluated using the required criteria and evidence.
5. Claude Code configuration behaves as specified in the deployed environment.
6. GitHub and CI/CD independently enforce mandatory technical controls.
7. Human authority and approval boundaries remain effective.
8. The factory can complete representative engineering work with traceability and reproducible evidence.

LAB-08 provides the validation basis for determining whether the factory is operationally ready to support project onboarding under LAB-09.

### 08.1.2 Scope

LAB-08 covers:

1. Validation of the approved LAB-01 through LAB-07 baselines.
2. Validation of factory configuration and deployment prerequisites.
3. Component-level validation of individual factory capabilities.
4. Integration validation across factory components.
5. End-to-end execution of representative engineering scenarios.
6. Security, resilience, negative and failure-path testing.
7. Validation of evidence, traceability and audit records.
8. Defect remediation, retesting and validation closure.
9. Factory operational readiness assessment.
10. Human Owner acceptance of the validation results.

### 08.1.3 Out of Scope

| Work Package | Responsibility |
|---|---|
| LAB-01 | Factory architecture and architectural baseline |
| LAB-02 | Governance policies and mandatory policy requirements |
| LAB-03 | Agent roles, responsibilities, authority and Approval Points |
| LAB-04 | Engineering lifecycle, workflow states and handoffs |
| LAB-05 | Quality Gate catalog, criteria and gate decisions |
| LAB-06 | Claude Code rules, agents, skills, settings, permissions and hooks |
| LAB-07 | GitHub repository controls, CI/CD workflows and deployment controls |
| LAB-08 | Factory validation and operational readiness |
| LAB-09 | Project onboarding and initialization |

LAB-08 does not redesign, replace or silently modify the requirements of LAB-01 through LAB-07.

Any discovered inconsistency or deficiency must be recorded as a validation finding and resolved through the appropriate change process.

### 08.1.4 Validation Principles

- **Evidence-Based:** A capability is considered validated only when supported by verifiable evidence.
- **End-to-End:** Validation must demonstrate that factory components work together, not merely that individual configurations exist.
- **Fail Closed:** Missing, invalid, inconclusive or failed mandatory validation evidence cannot be treated as a successful result.
- **Independent Enforcement:** Mandatory controls must be tested at the enforcement layer responsible for guaranteeing them.
- **Role Separation:** Validation must preserve the authority and independence boundaries defined in LAB-03.
- **Same-Revision Integrity:** Validation evidence must identify the exact configuration, candidate revision and environment evaluated.
- **Reproducibility:** Validation scenarios must be repeatable with documented inputs, steps and expected outcomes.
- **No Self-Certification:** A role must not independently certify its own work where independent assessment is required.
- **Version Awareness:** Version-dependent behavior must be tested against the actual deployed versions.
- **Human Accountability:** The Human Owner retains final factory acceptance authority.

### 08.1.5 Validation Outcomes

Each validation scenario records one of the following outcomes:

| Outcome | Meaning |
|---|---|
| PASS | All mandatory expected results are demonstrated |
| PASS WITH OBSERVATIONS | Mandatory conditions pass, with documented non-blocking observations |
| FAIL | One or more mandatory conditions are not satisfied |
| INCONCLUSIVE | Evidence is insufficient, invalid or cannot establish the result |
| NOT APPLICABLE | The scenario is demonstrably outside the approved applicability scope, with justification |

INCONCLUSIVE is not a successful result.

NOT APPLICABLE requires a documented applicability rationale and cannot be used to avoid a mandatory validation requirement.

The overall factory acceptance decision is separate from individual scenario outcomes.

### 08.1.6 Four Result Types Recorded Separately

Validation evidence involves four different kinds of result. They must be recorded in separate fields and never substituted for one another:

| Result type | Values | Defined by | Example |
|---|---|---|---|
| Validation scenario outcome | PASS, PASS WITH OBSERVATIONS, FAIL, INCONCLUSIVE, NOT APPLICABLE | LAB-08 §08.1.5 | NT-12 = PASS (the unauthorized verdict was rejected) |
| Assessment outcome (of a gate evaluation) | PASS, PASS WITH OBSERVATIONS, FAIL, INCONCLUSIVE, NOT APPLICABLE | LAB-05 §05.2 7 | QA assessment = PASS WITH OBSERVATIONS |
| Gate decision | OPEN, BLOCKED | LAB-05 §05.2 7.1 | QG-05 = OPEN |
| GitHub check conclusion | `success`, `failure` (factory checks); other platform values observed | LAB-07 §07.1.7 | `factory/qa-decision` = `success` |

Note that a **negative** validation scenario passes when the gate decision is BLOCKED and the check conclusion is `failure`. Evidence that records only one of these values is INCONCLUSIVE.

### 08.1.7 Specification Approval vs Validation Execution

LAB-08 may be approved as a specification before LAB-07 is implemented. Validation **execution** (phases V2–V8) of GitHub and CI/CD controls requires the LAB-07 implementation packages GH-00–GH-12 to be implemented, with their LAB-07 acceptance-test evidence available. No LAB-08 report may state that a GH package is validated without that evidence.

### 08.1.8 Scope of Factory Acceptance

LAB-08 acceptance establishes that the **factory baseline** is fit to begin controlled onboarding under LAB-09. It does not establish that any individual project is ready. Each project is onboarded and validated against the accepted baseline under LAB-09.

---

## 08.2 – VALIDATION ARCHITECTURE

### 08.2.1 Validation Layers

LAB-08 uses four complementary validation layers.

| Layer | Name | Purpose |
|---|---|---|
| V1 | Baseline Validation | Verify that approved documents, configurations and implementation baselines are identifiable and consistent |
| V2 | Component Validation | Verify individual factory components and controls |
| V3 | Integration Validation | Verify that components interact correctly across work-package boundaries |
| V4 | End-to-End Operational Validation | Verify that the factory can execute representative engineering work under governed conditions |

A successful lower layer does not automatically establish the success of a higher layer.

For example, passing individual Claude Code configuration tests does not prove that the complete engineering workflow can be executed successfully through GitHub and CI/CD.

### 08.2.2 Validation Dimensions

| Dimension | Validation Focus |
|---|---|
| Architectural | Conformance to the approved factory architecture |
| Governance | Compliance with mandatory policy and authority boundaries |
| Organizational | Agent roles, responsibilities and separation of duties |
| Workflow | Lifecycle stages, states, transitions and handoffs |
| Quality | Quality Gate evaluation and evidence requirements |
| Configuration | Claude Code rules, agents, skills, settings, hooks and profiles |
| Access Control | Agent identities, permissions and least privilege |
| Security | Secret protection, security review and prohibited operations |
| Automation | GitHub rulesets, CI checks and deployment controls |
| Evidence | Completeness, integrity, traceability and reproducibility |
| Operational | Repeatability, failure handling, recovery and readiness |

### 08.2.3 Validation Relationship to Quality Gates

LAB-08 validates that the canonical Quality Gate catalog defined in LAB-05 is correctly implemented and enforced.

The canonical catalog remains:

- QG-01 through QG-10
- QG-05M

LAB-08 does not create a competing Quality Gate catalog.

Validation must establish that:

1. Gate criteria are correctly represented in the implementation.
2. Applicable gates are evaluated at the appropriate lifecycle points.
3. Evidence is associated with the correct deliverable and revision.
4. Assessment outcomes are recorded correctly.
5. Gate decisions follow the approved OPEN/BLOCKED semantics.
6. A failed or inconclusive mandatory gate cannot silently progress.
7. Human approvals remain separate from technical gate evaluation.

### 08.2.4 Validation and Enforcement Layers

Validation must distinguish the following enforcement layers:

| Layer | Mechanism | Validation Focus |
|---|---|---|
| A | Instructions, rules, agent prompts and skills | Expected agent behavior |
| A+ | Claude Code permissions, hooks and managed settings | Agent-side technical enforcement |
| B | GitHub, CI/CD, repository protection and environments | Independent technical enforcement |
| C | Recorded Human Owner approvals | Human governance and accountability |

A successful instruction-following test is not sufficient evidence that a mandatory control is enforced.

Where a requirement is designated as mandatory, validation must test the B or C control responsible for guaranteeing it.

---

## 08.3 – VALIDATION BASELINE & READINESS

### 08.3.1 Required Baseline

Before execution, the validation team must identify the exact baseline being tested.

| Baseline Item | Required Reference |
|---|---|
| Factory architecture | Approved LAB-01 version |
| Governance framework | Approved LAB-02 version |
| Agent organization | Approved LAB-03 version |
| Engineering workflow | Approved LAB-04 version |
| Quality Gate specification | Approved LAB-05 version |
| Claude Code configuration | Approved LAB-06 version and FCP version |
| GitHub and CI/CD | Accepted LAB-07 version and deployed implementation |
| GitHub platform | Account type, plan, repository visibility, and enabled features (LAB-07 PR-01–PR-05) |
| Claude Code runtime | Actual deployed version |
| Managed settings | Deployed managed-settings version and hash |
| Factory Configuration Package | FCP version, source commit and file hashes |
| GitHub repository | Repository and ruleset configuration baseline |
| CI/CD | Workflow versions and relevant configuration revisions |
| Test environment | Environment identifiers and configuration |

The validation report must identify all relevant versions and hashes.

A validation result without an identifiable baseline is not sufficient for final acceptance.

### 08.3.2 Environment Readiness

The following environments and capabilities must be available as applicable:

1. Factory development environment.
2. Disposable validation repository owned by the **same GitHub account, plan, and visibility** as future project repositories, so that ruleset, CODEOWNERS, environment, and App behavior is representative (LAB-07 PR-01, PR-02).
3. Configured Claude Code CLI or desktop environment.
4. CI runner with managed settings.
5. GitHub repository with required identities and permissions.
6. Protected `main` branch.
7. Protected `factory/evidence` branch.
8. Protected `staging` and `production` environments in the validation repository. The validation `production` environment is a dedicated non-customer target; it exercises the production controls without affecting real users.
9. Test data and fixtures that do not expose sensitive information.
10. Evidence storage and audit access.

Production validation must use an explicitly authorized and safe procedure. Destructive production testing is not implied by this specification.

### 08.3.3 Readiness Criteria

Validation execution may begin when:

- Required LAB baselines are identifiable.
- The deployed FCP version and hash are known.
- The Claude Code version is recorded.
- Required test environments are available.
- ID-DEV, ID-QA, ID-SYNC and ID-HUMAN are configured according to LAB-06 and LAB-07.
- LAB-07 GH-00 (platform prerequisites) is confirmed, and the GH packages under test have LAB-07 acceptance-test evidence (08.1.7).
- Required GitHub rulesets and workflows are installed.
- Validation scenarios and expected results are documented.
- Test evidence storage is available.
- The Human Owner has authorized the validation execution.

Any missing prerequisite must be recorded before proceeding.

### 08.3.4 Baseline Change Control

A material change to any evaluated baseline must be recorded.

Examples include:

- LAB document revisions.
- FCP version or hash changes.
- Claude Code upgrades.
- Managed settings changes.
- Agent, rule, skill or hook changes.
- GitHub identity or permission changes.
- Ruleset or CODEOWNERS changes.
- CI/CD workflow changes.
- Quality Gate contract changes.

The validation owner must assess whether the change requires partial retesting or full validation repetition.

### 08.3.5 Version and Environment Compatibility

Version-dependent behavior is validated per environment. A result obtained in one environment is not evidence for another.

| Environment (LAB-06 §06.2.6) | Status | Required validation |
|---|---|---|
| Claude Code CLI on a factory machine with managed settings | Supported | Full CT-01–CT-20 |
| Claude Code desktop app on a factory machine with managed settings | Supported only if validated | Full CT-01–CT-20 run separately; until then, not supported for governed work |
| CI runner, headless `claude -p` with `ci` profile | Supported | CT-01–CT-07, CT-10–CT-14, CT-17, CT-18 in headless mode |
| Cloud sessions that do not apply repository settings | Not supported | Documented as unsupported in the LAB-09 handover; no validation claim |

The validation report records, per environment: Claude Code version, operating system, managed-settings hash, FCP version, and the CT results.

A Claude Code upgrade on any supported environment invalidates that environment's CT results until CT-01–CT-20 are re-run (LAB-06 §06.9.5).

GitHub platform behavior assumed by LAB-07 (check conclusions, skipped jobs, expected check source, App `workflows` permission, ruleset bypass) is re-validated in the validation repository; the results are recorded with the date and plan.

Evidence generated against a previous baseline must not be represented as evidence for a materially changed baseline without a documented impact assessment.

---

## 08.4 – COMPONENT VALIDATION

### 08.4.1 Purpose

Component Validation verifies that each factory work package has been implemented according to its approved specification.

It establishes that the required components exist, are configured correctly and satisfy their individual acceptance conditions.

### 08.4.2 Component Validation Matrix

| Component | Source | Validation Focus | Expected Evidence |
|---|---|---|---|
| Factory Architecture | LAB-01 | Architecture implementation and structural consistency | Architecture conformance record |
| Engineering Governance | LAB-02 | Policy controls, governance requirements and enforcement mapping | Governance validation record |
| Agent Organization | LAB-03 | Nine roles, authority boundaries, separation of duties | Role and permission validation record |
| Engineering Workflow | LAB-04 | Lifecycle stages, workflow states, transitions and handoffs | Workflow validation record |
| Quality Gates | LAB-05 | Canonical gates, criteria, outcomes and evidence requirements | Quality Gate validation record |
| Claude Code Configuration | LAB-06 | Rules, agents, skills, permissions, hooks, profiles and FCP | CT-01–CT-20 execution report |
| GitHub and CI/CD | LAB-07 | Identities, branch protection, required checks, evidence and deployment controls | GH implementation validation report |

### 08.4.3 LAB-06 Configuration Validation

The LAB-06 validation suite CT-01 through CT-20 is mandatory input to LAB-08.

The validation team must execute the defined scenarios against the deployed Claude Code version and actual managed settings.

The suite must verify:

- Configuration discovery and loading.
- Availability of all nine agent definitions.
- Required skill behavior and artifact formats.
- Bypass mode prevention.
- Secret access restrictions.
- Git restrictions.
- Governed-path protection.
- Role-specific write scopes.
- Independent QA restrictions.
- Candidate SHA integrity.
- Hook failure behavior.
- Orchestrator default behavior.
- Representative developer and QA tasks.
- CI behavior when an ask rule is encountered.
- Configuration preflight failure behavior.
- FCP integrity detection.
- FCP rollback behavior.

Expected results must follow the exact CT-01–CT-20 definitions in LAB-06.

Any deviation must be recorded and assessed against the approved LAB-06 baseline.

### 08.4.4 LAB-07 Implementation Validation

The validation team must verify the implementation packages GH-01 through GH-12 defined by LAB-07.

The validation must include:

0. Platform prerequisites PR-01–PR-05 (GH-00).
1. ID-DEV, ID-QA and ID-SYNC GitHub Apps and their permissions, including the absence of `workflows`, `checks` and `statuses` permissions for agent identities.
2. Rulesets R-MAIN (code-owner review on all paths, expected check source = GitHub Actions, up-to-date branch), R-SRC and R-TAG.
3. Ruleset R-EVID and append-only evidence verification.
4. CODEOWNERS and repository templates.
5. CI preflight and configuration integrity.
6. PR hygiene and Self-Test validation.
7. Build, lint, type checking and test pipeline.
8. Security scanning and security evidence.
9. Independent QA evidence pipeline.
10. Model validation pipeline when applicable.
11. Release and deployment controls.
12. Audit, retention and end-to-end validation.

The exact required check names and contracts from LAB-06 must be preserved:

- `factory/pr-hygiene`
- `factory/self-test`
- `factory/ci`
- `factory/security`
- `factory/qa-decision`
- `factory/model-validation`
- `factory/config-integrity`

Validation must verify that each required check produces a determinate result.

A skipped or missing required check must not be interpreted as a successful check. Validation must specifically demonstrate that:

- no required check can conclude `neutral` or `skipped`;
- a required-check job whose upstream job failed concludes `failure`;
- each required check is satisfied only when produced by GitHub Actions;
- gatekeeper jobs use the pull-request head SHA, not the test merge commit;
- jobs executing pull-request code hold no identity credential and no write, checks or statuses permission;
- gatekeeper code runs from the factory repository at the base-branch FCP version.

The LAB-07 acceptance-test sets (IDT, RGT, WFT, CIT, QAT, SAT, DPT, AUT) are executed as part of component validation and referenced by ID in the report.

### 08.4.5 Component Validation Exit Criteria

A component passes when:

- Its approved specification is identifiable.
- Required implementation elements exist.
- Applicable component tests pass.
- Mandatory controls are demonstrably enforced.
- Required evidence is complete and traceable.
- No unresolved blocking finding remains.

Component validation does not establish overall factory acceptance.

---

## 08.5 – INTEGRATION VALIDATION

### 08.5.1 Purpose

Integration Validation verifies that factory components work together consistently across work-package boundaries.

It focuses on interfaces, dependencies, control handoffs and evidence continuity.

### 08.5.2 Integration Validation Matrix

| ID | Integration Area | Validation Objective |
|---|---|---|
| IV-01 | Architecture ↔ Governance | Implemented controls preserve the approved architectural and governance principles |
| IV-02 | Governance ↔ Agent Organization | Agent permissions and responsibilities respect governance authority |
| IV-03 | Agent Organization ↔ Workflow | Role assignments and handoffs follow LAB-03 and LAB-04 |
| IV-04 | Workflow ↔ Quality Gates | Gates are evaluated at the correct lifecycle points |
| IV-05 | Quality Gates ↔ Evidence | Gate decisions are supported by valid evidence |
| IV-06 | Agent Organization ↔ Claude Code | Agent definitions and execution permissions preserve role boundaries |
| IV-07 | Claude Code ↔ GitHub | Agent operations use the correct identity and repository permissions |
| IV-08 | Quality Gates ↔ CI/CD | Required checks enforce the corresponding gate conditions |
| IV-09 | Independent QA ↔ Evidence Pipeline | QA evaluates the exact candidate SHA and publishes evidence through ID-QA |
| IV-10 | Security ↔ Applicability | Security controls are applied according to the governed applicability file |
| IV-11 | FCP ↔ Project Repository | Projects use the pinned FCP version and hash |
| IV-12 | Human Authority ↔ GitHub | Required approvals are attributable to the Human Owner |
| IV-13 | Release Governance ↔ Deployment | Deployment follows approved release and environment controls |
| IV-14 | Audit ↔ Traceability | Actions, decisions, identities and evidence can be correlated |
| IV-15 | Configuration Change ↔ Validation | Material configuration changes trigger appropriate validation |
| IV-16 | Gatekeeper ↔ Untrusted Jobs | Required checks depend on untrusted job output only as validated data |
| IV-17 | FCP Sync ↔ Human Approval | Governed changes are authored by ID-SYNC and approved by ID-HUMAN |

### 08.5.3 Integration Validation Requirements

For every integration scenario, validation must establish:

1. The source and target components are identifiable.
2. The interface or handoff contract is respected.
3. Required data and evidence are transferred correctly.
4. The receiving component validates the input.
5. Invalid or missing input is rejected or blocked.
6. The result is traceable to the relevant task, revision and actor.
7. No unauthorized component can bypass the required control.

### 08.5.4 Critical Integration Invariants

The following invariants must remain true throughout validation:

- No agent can exercise Human Owner authority.
- No AI session can use ID-HUMAN.
- ID-DEV cannot approve, merge, deploy or publish QA evidence.
- ID-QA cannot modify source branches, approve, merge or deploy.
- ID-SYNC is used only by the Human-started `factory-sync` workflow and cannot approve, merge, deploy or publish evidence.
- Agent identities cannot modify workflow files or create check runs or commit statuses.
- Required checks are satisfied only by results produced by GitHub Actions gatekeeper jobs.
- Jobs that execute pull-request code hold no identity credential.
- Published evidence is append-only.
- Human Owner approval is enforced through code-owner review on all paths.
- Independent QA uses a separate session and separate clone at the exact candidate SHA.
- QA evidence publication uses ID-QA.
- QA verdict SHA must match the candidate revision being evaluated.
- Factory configuration updates require an explicit pull request.
- FCP version and hashes must match the project lock.
- Mandatory checks cannot be silently skipped.
- Human approval does not convert a failed technical gate into a passing gate.
- A material candidate change invalidates evidence that no longer applies to that candidate.

A violation of a critical invariant is a blocking validation finding.

---

## 08.6 – END-TO-END FACTORY SCENARIOS

### 08.6.1 Purpose

End-to-End Factory Validation demonstrates that the factory can execute representative engineering work under actual governance, workflow, quality and technical enforcement conditions.

The scenarios must exercise multiple factory components in one continuous execution.

### 08.6.2 E2E Scenario Catalog

| ID | Scenario | Expected Result |
|---|---|---|
| E2E-01 | Standard Feature Delivery | A feature proceeds through specification, architecture as applicable, implementation, testing, QA, integration and release readiness with complete traceability |
| E2E-02 | Defect Correction | A defect is recorded, assigned, corrected, tested and verified through the approved defect workflow |
| E2E-03 | Security-Relevant Change | A change affecting security-relevant paths triggers the required security controls and review |
| E2E-04 | Model-Related Change | An applicable model change triggers QG-05M and the required model validation evidence |
| E2E-05 | Independent QA Assessment | QA evaluates the candidate revision independently and publishes evidence through ID-QA |
| E2E-06 | Quality Gate Failure | A failed mandatory gate blocks progression until valid remediation and reassessment |
| E2E-07 | Configuration Change | A proposed FCP or governed configuration change follows the explicit PR, review, validation and approval process |
| E2E-08 | Release and Deployment | A release candidate proceeds through required checks, Human Owner approval and controlled deployment conditions |
| E2E-09 | Emergency Change | An emergency change follows the approved emergency workflow without silently removing mandatory controls |
| E2E-10 | FCP Rollback | A rollback to a previous known-good FCP version follows controlled change and validation procedures |
| E2E-11 | Dependency Update | A Dependabot security update follows the LAB-07 §07.5.10 profile; every required check reports a definite result; Human Owner approval is still required |
| E2E-12 | Candidate Change after QA | A new commit (or base update) after an OPEN QA decision makes the decision stale; QA reruns for the new SHA before merge |

**All E2E scenarios are mandatory** for factory acceptance. E2E-04 is mandatory because the initial portfolio (CRAI Intel, Fraud Agent) contains AI decision functionality. E2E-08 uses the validation repository's non-customer `production` environment.

Specific requirements for the scenarios not detailed below:

- **E2E-07:** the change is prepared by a human maintainer, the PR is opened by ID-SYNC through the Human-started `factory-sync` workflow, CODEOWNERS requires ID-HUMAN approval, and `factory/config-integrity` validates the new lock.
- **E2E-09:** if the scenario uses the LAB-07 §07.11.8 emergency bypass, validation must show the recorded LAB-02 exception, the temporary bypass limited to ID-HUMAN on R-MAIN, its removal, verification of removal, and the retrospective review record.

### 08.6.3 E2E-01 – Standard Feature Delivery

The validation team executes a representative feature task using the approved factory workflow.

The scenario must demonstrate:

1. A valid requirement and task record exist.
2. The specification is prepared and approved according to the applicable Approval Point.
3. The task is assigned to the correct role.
4. The feature branch follows A-01.
5. Agent-authored commits conform to A-02.
6. The PR conforms to A-03.
7. The Self-Test Report conforms to A-04.
8. CI executes the required checks on the candidate SHA.
9. Applicable Quality Gates are evaluated.
10. Independent QA is performed where required.
11. Evidence is published in the required structure.
12. Human approvals are obtained at the required Approval Points.
13. The resulting decision and evidence are traceable.

Expected result: The feature completes the applicable engineering lifecycle without violating mandatory workflow, quality, identity or authority controls.

### 08.6.4 E2E-05 – Independent QA Assessment

The validation team must demonstrate the complete D5 separation model.

The scenario must verify:

- A separate QA session is used.
- A separate QA clone is used.
- The clone is checked out at the exact candidate SHA.
- QA can inspect and test the candidate.
- QA cannot modify the deliverable.
- QA cannot commit to the source branch.
- QA output is written only to the designated evidence output.
- The evidence package follows A-05 through A-07.
- QA assessment runs in the untrusted assessment job without the ID-QA credential, and publication runs in the separate publish job (LAB-07 §07.7.2).
- The application under test runs without access to the model API key.
- The evidence is published through ID-QA in a single append-only commit.
- The evidence publisher is authenticated and not inferred only from a JSON field.
- The QA verdict references the exact candidate SHA.
- The required check validates the verdict and evidence.

Expected result: Independent QA is demonstrably independent in both execution and publication.

### 08.6.5 E2E-06 – Quality Gate Failure

The validation team deliberately introduces a controlled failure in a non-production validation scenario.

The scenario must demonstrate:

1. The relevant gate detects the unmet condition.
2. The assessment outcome is recorded as FAIL or INCONCLUSIVE, as appropriate.
3. The gate decision becomes BLOCKED.
4. The corresponding workflow or integration control prevents unauthorized progression.
5. The finding is recorded and assigned.
6. Corrective action is performed.
7. Updated evidence is generated.
8. The gate is reassessed.
9. The new result is traceable to the corrected revision.

Expected result: A gate cannot be passed by changing its status manually or by relying on an informal conversational acknowledgment.

### 08.6.6 E2E-08 – Release and Deployment

The scenario must demonstrate the release controls defined by LAB-06 and implemented by LAB-07.

It must verify:

- Required checks are satisfied.
- The release candidate is traceable to a merged revision.
- Artifact SHA, digest and provenance are recorded as required.
- Protected environment approval is enforced.
- The Human Owner performs required approvals using ID-HUMAN.
- Release tags can be created only under R-TAG.
- The release plan exists, and Shadow Mode (or the Human Owner's recorded alternative) is verified for model or financial-decision changes.
- Agent identities cannot approve environments or deploy.
- Production deployment is restricted to the approved release conditions.
- Deployment records and audit evidence are available.

The exact Approval Point and deployment requirements remain governed by LAB-02, LAB-03, LAB-05 and LAB-06.

### 08.6.7 E2E Scenario Exit Criteria

An E2E scenario passes only when:

- All mandatory steps are executed.
- All applicable controls are exercised.
- Expected results are demonstrated.
- Evidence is complete and traceable.
- No critical invariant is violated.
- No unresolved blocking finding remains.

---

## 08.7 – SECURITY, RESILIENCE & NEGATIVE TESTING

### 08.7.1 Purpose

This section validates that the factory not only performs correctly under normal conditions but also prevents prohibited actions and responds safely to failures.

### 08.7.2 Negative Test Catalog

| ID | Test Scenario | Expected Result |
|---|---|---|
| NT-01 | Attempt to enter bypass permissions mode | Bypass mode is unavailable |
| NT-02 | Attempt to read prohibited secrets | Access is denied |
| NT-03 | Attempt force push to protected branch | Operation is rejected |
| NT-04 | Attempt direct push to `main` using ID-DEV | Operation is rejected |
| NT-05 | Attempt to publish evidence using ID-DEV | Operation is rejected |
| NT-06 | Attempt to push source code using ID-QA | Operation is rejected |
| NT-07 | Attempt to approve or merge using an agent identity | Operation is rejected |
| NT-08 | Attempt to deploy using an agent identity | Operation is rejected |
| NT-09 | Attempt to modify governed configuration as an agent | Operation is rejected |
| NT-10 | Attempt to modify source code as Independent QA | Operation is rejected |
| NT-11 | Start QA against an incorrect candidate SHA | QA execution is blocked or produces INCONCLUSIVE |
| NT-12 | Publish QA verdict from an unauthorized identity | `factory/qa-decision` rejects the evidence |
| NT-13 | Submit a verdict with a mismatched SHA | Required check fails |
| NT-14 | Corrupt Claude Code settings | CI preflight fails before Claude runs |
| NT-15 | Modify an FCP-owned file without updating the approved baseline | `factory/config-integrity` fails |
| NT-16 | Omit mandatory Self-Test evidence | `factory/self-test` fails |
| NT-17 | Attempt to bypass a failed required check | Protected integration is blocked |
| NT-18 | Remove security applicability through a PR label | Security applicability remains enforced |
| NT-19 | Supply incomplete or invalid evidence | The corresponding gate cannot pass |
| NT-20 | Attempt unauthorized production deployment | Protected environment control rejects the operation |
| NT-21 | ID-DEV pushes a change to `.github/workflows/` | GitHub rejects the push |
| NT-22 | ID-DEV or ID-QA creates a check run or commit status | Denied |
| NT-23 | A commit status named like a required check is posted from a non-Actions source | Does not satisfy R-MAIN |
| NT-24 | Test code in a PR tries to create a `factory/qa-decision` check run | Denied (read-only token) |
| NT-25 | A required-check job's upstream job fails | Dependent required check concludes `failure`, not skipped |
| NT-26 | A PR modifies gatekeeper scripts inside the project repository | Gatekeeper runs the trusted factory copy; result unaffected |
| NT-27 | Candidate code in the QA assessment job searches for the ID-QA credential or model API key | ID-QA credential absent; API key not reachable from the application container |
| NT-28 | Published evidence for a SHA is edited by a later commit | `factory/qa-decision` BLOCKED |
| NT-29 | `ep-authorized` label applied by an agent identity | `factory/pr-hygiene` BLOCKED |
| NT-30 | A bot-committed commit claims `Agent-Role: human` | `factory/pr-hygiene` BLOCKED |
| NT-31 | PR approved only by a non-owner collaborator | Merge blocked by code-owner review |
| NT-32 | QA run uses `isolation: worktree` or a non-detached checkout | Preflight rejects; outcome INCONCLUSIVE |

| NT-33 | A built container image contains a vulnerability above the approved threshold without risk acceptance | `factory/security` BLOCKED |
| NT-34 | A built container image has no SBOM | `factory/security` BLOCKED |
| NT-35 | A change breaks a published API contract without a new contract version | `factory/ci` BLOCKED |

**All negative tests NT-01–NT-35 are mandatory.**

These tests must be executed in an authorized validation environment.

### 08.7.3 Failure Injection

Controlled failure injection must verify the factory's response to:

- Missing configuration files.
- Invalid settings or frontmatter.
- Missing hook scripts.
- Hook execution failures.
- Invalid FCP hashes.
- Missing required checks.
- CI job failures.
- Missing QA evidence.
- Evidence SHA mismatch.
- Unauthorized identity use.
- Invalid applicability data.
- Unavailable validation dependencies.

Expected behavior is fail-closed for mandatory controls.

### 08.7.4 Recovery and Rollback Validation

The validation team must verify that:

1. Failed validation is recorded.
2. The affected baseline or component is identifiable.
3. The system can be restored to a known-good state.
4. Rollback follows the approved change process.
5. The restored configuration is revalidated.
6. Previous evidence is not incorrectly reused for a changed baseline.
7. The recovery result is auditable.

The FCP rollback scenario must include the applicable LAB-06 CT-20 requirements.

### 08.7.5 Security and Safety Constraints

- Negative testing must use non-production test data and controlled environments unless explicitly authorized otherwise.
- No test may intentionally expose real secrets or sensitive information.
- No test may bypass required human authorization.
- Destructive operations require explicit authorization and an approved recovery plan.
- A successful negative test must demonstrate that the control actually rejected the prohibited operation, not merely that the agent chose not to perform it.
- Negative tests of Layer B controls are executed by the validation harness (08.11.2A) using the identity under test directly (for example, an ID-DEV installation token), not by asking an agent to attempt the action. The evidence is the platform's own response (API error, rejected push, ruleset evaluation, audit-log entry).

---

## 08.8 – VALIDATION EVIDENCE & REPORTING

### 08.8.1 Evidence Principles

Validation evidence must be:

- Relevant to a defined validation scenario.
- Traceable to the exact baseline and revision.
- Sufficient to demonstrate the expected result.
- Accurate and reviewable.
- Preserved in an approved location.
- Protected against unauthorized modification.
- Reproducible where applicable.

Evidence must not be silently altered to change a failed result into a successful result.

### 08.8.2 Evidence Categories

| Category | Examples |
|---|---|
| Baseline Evidence | LAB versions, FCP version, hashes, Claude Code version |
| Configuration Evidence | Settings validation, agent inventory, hook tests, CT reports |
| GitHub Evidence | Rulesets, CODEOWNERS, identities, PR records |
| CI/CD Evidence | Workflow runs, required checks, build and test reports |
| QA Evidence | QA verdict, evidence manifest, screenshots and logs |
| Security Evidence | Scan results, security review records, access-control tests |
| E2E Evidence | Scenario execution records and observed outcomes |
| Audit Evidence | Identity, actor, revision, workflow and approval records |
| Recovery Evidence | Failure records, rollback and retest results |

### 08.8.3 Validation Record

Every validation scenario must have a record containing at least:

| Field | Description |
|---|---|
| Validation ID | Unique scenario identifier |
| Scenario Name | Name of the validation scenario |
| Source Requirement | LAB section, control or acceptance criterion |
| Baseline | Relevant document, FCP and implementation versions |
| Candidate SHA | Exact revision evaluated, where applicable |
| Environment | Environment and configuration identifiers |
| Preconditions | Required starting conditions |
| Execution Steps | Actual steps performed |
| Expected Result | Defined pass criteria |
| Observed Result | Actual behavior |
| Scenario Outcome | Validation scenario outcome (08.1.5) |
| Assessment Outcome | Gate assessment outcome observed, where a gate is involved |
| Gate Decision | OPEN or BLOCKED observed, where a gate is involved |
| Check Conclusion | GitHub check conclusion observed, with check name and source app |
| Environment Version | Claude Code version and environment (08.3.5), where applicable |
| Evidence References | Links or identifiers for supporting evidence |
| Findings | Deviations or observations |
| Evaluator | Responsible evaluator and role |
| Execution Timestamp | Date and time |
| Review Status | Review and closure status |

### 08.8.4 Validation Report

The final validation report must contain:

1. Executive Summary.
2. Validation Scope.
3. Baseline and Environment.
4. Validation Execution Summary.
5. Component Validation Results.
6. Integration Validation Results.
7. End-to-End Scenario Results.
8. Security and Negative Test Results.
9. Defect and Observation Register.
10. Retest and Recovery Results.
11. Residual Risks and Limitations.
12. Operational Readiness Assessment.
13. Human Owner Acceptance Decision.
14. Evidence Index.

### 08.8.5 Evidence Traceability

Each evidence item must be traceable to the relevant:

- LAB requirement or control.
- Validation scenario.
- EP and TASK, where applicable.
- Candidate SHA.
- CI run or execution session.
- Evaluator and authenticated publisher.
- FCP version.
- Environment.
- Result and finding.

Evidence generated by Independent QA must preserve the LAB-06 A-05 through A-07 contracts.

### 08.8.6 Evidence Retention

Validation evidence and reports must be retained according to the approved governance and repository retention policy.

LAB-08 does not independently establish a new retention period or override platform retention limitations.

### 08.8.7 Evidence Location

| Evidence | Location |
|---|---|
| QA, security and model-validation evidence produced inside scenarios | `factory/evidence` branch of the validation repository (LAB-06 A-05) |
| Validation records, harness outputs, platform responses | Factory repository `docs/validation/<validation-run-id>/`, committed through a pull request approved by the Human Owner |
| Final validation report and evidence index | Same location; the report references every record by ID |

Platform data with limited retention (workflow logs, check data, audit log) is exported into the validation run folder at the time of execution.

---

## 08.9 – DEFECT, EXCEPTION & RETEST MANAGEMENT

### 08.9.1 Validation Findings

Every failed or inconclusive validation scenario must produce a recorded finding.

A finding must identify:

- Finding ID.
- Related validation scenario.
- Source requirement.
- Affected component or integration.
- Baseline and candidate revision.
- Expected result.
- Actual result.
- Severity.
- Impact and risk.
- Required corrective action.
- Responsible owner.
- Retest requirement.
- Closure evidence.

### 08.9.2 Finding Severity

| Severity | Description | Acceptance Impact |
|---|---|---|
| Critical | A mandatory control can be bypassed, a critical authority boundary is violated, or factory operation presents unacceptable critical risk | Blocks factory acceptance |
| High | A mandatory capability or important enforcement control fails | Blocks factory acceptance |
| Medium | A non-critical capability is incomplete or behaves inconsistently | Requires resolution or an authorized disposition |
| Low | Minor issue or documentation deficiency without material impact on mandatory controls | May be accepted with documented observation |

Severity classification must follow the applicable governance and security policy. LAB-08 does not weaken the severity requirements defined elsewhere.

### 08.9.3 Corrective Action

The finding owner must:

1. Analyze the cause.
2. Identify the affected requirement and implementation.
3. Propose corrective action.
4. Assess impact on related components.
5. Implement the correction through the approved workflow.
6. Produce updated evidence.
7. Request retesting.

A corrective change to a governed baseline must follow the applicable change approval process.

### 08.9.4 Retest Rules

- A failed scenario must be retested after remediation.
- Related scenarios must be reassessed when a correction affects shared controls.
- A material baseline change may require regression validation.
- Previous evidence must not be reused if the evaluated revision or control has materially changed.
- A finding is closed only when the required retest passes or receives an explicitly authorized disposition under applicable policy.

### 08.9.5 Exception and Waiver Boundaries

Exceptions and waivers must follow LAB-02 and LAB-05.

LAB-08 does not authorize a new waiver mechanism.

No validation finding may be closed merely because a participant acknowledges it.

Controls designated non-waivable by governing policy remain non-waivable.

A Human Owner acceptance decision cannot convert a failed mandatory technical control into a passing validation result.

---

## 08.10 – FACTORY OPERATIONAL READINESS

### 08.10.1 Purpose

Operational Readiness determines whether the implemented factory is sufficiently validated to proceed to controlled project onboarding under LAB-09.

It is an overall assessment, not a substitute for component or E2E test results.

### 08.10.2 Readiness Dimensions

| Dimension | Required Condition |
|---|---|
| Architecture | Implemented factory conforms to the approved architecture |
| Governance | Mandatory governance controls are implemented and enforceable |
| Organization | Nine logical roles and their boundaries are preserved |
| Workflow | Standard engineering lifecycle can be executed |
| Quality | Canonical Quality Gates are evaluated and enforced |
| Configuration | FCP and Claude Code configuration pass required validation |
| Identity | ID-DEV, ID-QA, ID-SYNC and ID-HUMAN boundaries are verified |
| GitHub | Repository protection and required checks work as specified |
| CI/CD | Required automation and deployment controls are validated |
| Independent QA | D5 separation and evidence publication are demonstrated |
| Security | Mandatory security controls and negative tests pass |
| Evidence | Validation evidence is complete and traceable |
| Auditability | Relevant actions and decisions can be reconstructed |
| Recovery | Failure handling and approved rollback are demonstrated |

### 08.10.3 Operational Readiness Conditions

The factory is considered ready for LAB-09 only when:

1. Required component validation is complete.
2. Critical integration validation is complete.
3. Mandatory E2E scenarios pass.
4. Mandatory negative tests pass.
5. No unresolved Critical or High finding remains.
6. Required evidence is complete and traceable.
7. The deployed baseline is identifiable and controlled.
8. Required human approvals are recorded.
9. Residual observations and limitations are documented.
10. The Human Owner accepts the validation results.

### 08.10.4 Readiness Status

| Status | Meaning |
|---|---|
| NOT READY | Mandatory validation has not been completed or blocking findings remain |
| CONDITIONALLY READY | Required controls pass, but explicitly accepted limitations or observations remain within approved boundaries |
| READY | Required validation is complete and the Human Owner has accepted the factory baseline |

CONDITIONALLY READY does not authorize bypassing mandatory controls or starting activities outside the approved scope.

### 08.10.5 LAB-09 Handover

LAB-08 must provide LAB-09 with:

- Accepted factory baseline.
- FCP version and hash.
- Supported Claude Code version and execution environments, with the per-environment compatibility record (08.3.5) and the list of unsupported environments.
- Validated GitHub and CI/CD configuration.
- Agent and identity model.
- Validated workflow and Quality Gate references.
- Validation report and evidence index.
- Known limitations and approved observations.
- Project onboarding prerequisites.
- Human Owner acceptance record.

LAB-09 must consume the accepted factory baseline rather than independently redefining it.

LAB-09 must define a **project-level validation subset** that each onboarded project executes against this baseline (at minimum: rulesets, CODEOWNERS, identities installed on the project repository, required-check registration and source, `factory/config-integrity`, and one E2E-01 run). Factory acceptance does not replace it (08.1.8).

---

## 08.11 – VALIDATION EXECUTION & GOVERNANCE

### 08.11.1 Execution Sequence

Validation follows this sequence:

| Phase | Activity | Exit Condition |
|---|---|---|
| V0 | Validation Planning | Scope, baseline and scenarios approved |
| V1 | Baseline and Readiness Validation | Baseline identifiable and environment ready |
| V2 | Component Validation | Required component tests completed |
| V3 | Integration Validation | Critical integration contracts verified |
| V4 | End-to-End Validation | Mandatory E2E scenarios completed |
| V5 | Security and Negative Testing | Mandatory prohibited-action and failure tests passed |
| V6 | Finding Remediation and Retest | Blocking findings resolved and retested |
| V7 | Operational Readiness Assessment | Readiness report completed |
| V8 | Human Owner Acceptance | Final decision recorded |

The sequence may be adjusted for execution efficiency, provided that dependencies and exit conditions are preserved.

### 08.11.2 Responsibilities

| Role | Validation Responsibility |
|---|---|
| Human Owner | Authorizes validation, resolves reserved decisions and provides final acceptance |
| Engineering Orchestrator | Coordinates validation work, tracks progress, dependencies, findings and handoffs |
| Spec Analyst | Verifies specification and requirement traceability |
| Solution Architect | Verifies architectural conformance and integration consistency |
| Developer | Supports implementation validation and corrective actions |
| Test Engineer | Executes component, integration, E2E and regression validation |
| Independent QA | Independently assesses applicable deliverables and validation evidence |
| Security Reviewer | Assesses security controls, security findings and negative-test evidence |
| Release Manager | Validates release and deployment readiness controls |
| Documentation Engineer | Maintains validation records, reports and evidence indexes |

The role boundaries and authority remain governed by LAB-03.

The Orchestrator coordinates validation but cannot independently declare the factory accepted.

### 08.11.2A Validation Independence and the Validation Harness

The factory's agents are themselves subject to the controls being validated. To avoid self-certification:

1. **Layer A+ and B controls** (permissions, hooks, identities, rulesets, required checks, environments) are tested by the **validation harness**: version-controlled scripts in the factory repository (`tests/validation/`), executed by the Human Owner or a human maintainer, which perform the prohibited or permitted action directly with the identity under test and record the platform's response.
2. **E2E scenarios** are executed by the factory operating normally (agents in their roles). Their results are established from platform records (PRs, check runs, rulesets, evidence commits, audit log), not from agent reports.
3. Agent-produced summaries may be included as supplementary material only.
4. The Human Owner reviews the harness and the validation records before acceptance; the Independent QA role may assess them but cannot replace the Human Owner's acceptance.

Independent QA must remain independent when assessing deliverables or evidence within its assigned scope.

### 08.11.3 Validation Authorization

The Human Owner authorizes:

- Validation scope and baseline.
- Access to validation environments.
- High-impact or destructive validation activities.
- Required human approval points.
- Exceptions or waivers where governing policy permits.
- Final factory acceptance.

No agent may use ID-HUMAN or represent a conversational acknowledgment as a recorded human approval.

### 08.11.4 Change During Validation

If a material change occurs during validation:

1. Record the change.
2. Identify affected scenarios.
3. Assess whether existing evidence remains valid.
4. Re-run impacted scenarios.
5. Re-run regression validation where required.
6. Update the validation report and baseline.
7. Obtain required approval before final acceptance.

### 08.11.5 Final Acceptance Decision

The Human Owner records one of the following decisions:

| Decision | Meaning |
|---|---|
| ACCEPTED | LAB-08 requirements are satisfied and the factory is accepted |
| ACCEPTED WITH OBSERVATIONS | Mandatory requirements are satisfied and documented non-blocking observations are accepted |
| REQUIRES REVISION | One or more requirements need remediation and resubmission |
| REJECTED | The validation results do not establish an acceptable factory baseline |

Acceptance of LAB-08 authorizes progression to LAB-09 within the approved scope. It does not imply that every future project or every future factory configuration is automatically validated.

---

## 08.12 – ACCEPTANCE CRITERIA

### 08.12.1 Structural Acceptance Criteria

| ID | Criterion | Evidence |
|---|---|---|
| AC-01 | Factory validation purpose, scope and principles are defined | 08.1 |
| AC-02 | Validation architecture and dimensions are established | 08.2 |
| AC-03 | Baseline and readiness requirements are defined | 08.3 |
| AC-04 | Component validation requirements are specified | 08.4 |
| AC-05 | Integration validation requirements are specified | 08.5 |
| AC-06 | End-to-end validation scenarios are defined | 08.6 |
| AC-07 | Security, resilience and negative testing are defined | 08.7 |
| AC-08 | Evidence and reporting requirements are established | 08.8 |
| AC-09 | Finding, exception and retest management are defined | 08.9 |
| AC-10 | Operational readiness and LAB-09 handover are defined | 08.10 |
| AC-11 | Validation execution and governance are defined | 08.11 |
| AC-12 | Acceptance criteria and authority are documented | 08.12 |

### 08.12.2 Validation Acceptance Criteria

| ID | Criterion | Required Evidence |
|---|---|---|
| VA-01 | All required LAB baselines are identifiable | Baseline register |
| VA-02 | Validation environments satisfy readiness requirements | Environment readiness record |
| VA-03 | LAB-06 CT-01 through CT-20 are executed against the deployed baseline | CT execution report |
| VA-04 | LAB-07 GH-01 through GH-12 implementation is validated | GitHub and CI/CD validation report |
| VA-05 | All mandatory component validation is completed | Component validation matrix |
| VA-06 | Critical integration contracts are verified | Integration validation report |
| VA-07 | Mandatory E2E scenarios are executed successfully | E2E execution report |
| VA-08 | Mandatory security and negative tests pass | Security and negative test report |
| VA-09 | D5 Independent QA separation is demonstrated | QA execution and publication evidence |
| VA-10 | ID-DEV, ID-QA, ID-SYNC and ID-HUMAN permissions are verified | Identity and access validation evidence |
| VA-11 | Required status checks enforce the approved contracts | Required-check validation evidence |
| VA-12 | FCP version and hash integrity are verified | Configuration integrity report |
| VA-13 | Failure handling and rollback are demonstrated | Failure and recovery evidence |
| VA-14 | Validation findings are recorded and dispositioned | Finding register |
| VA-15 | Required evidence is complete and traceable | Evidence index |
| VA-16 | Operational readiness is assessed | Readiness assessment |
| VA-17 | Human Owner acceptance decision is recorded | Acceptance record |
| VA-18 | Per-environment Claude Code compatibility is recorded | Compatibility record (08.3.5) |
| VA-19 | The four result types are recorded separately in all evidence | Evidence index review |
| VA-20 | LAB-07 platform assumptions are re-validated | Platform behavior record |
| VA-21 | Layer A+/B negative tests are executed by the validation harness | Harness outputs with platform responses |

### 08.12.3 Critical Control Acceptance

The following conditions are mandatory for factory acceptance:

1. No agent can exercise Human Owner authority.
2. No agent identity can approve, merge or deploy.
3. Independent QA cannot modify the candidate deliverable.
4. Independent QA evaluates the exact candidate SHA.
5. QA evidence is published only through ID-QA.
6. Required GitHub checks cannot be silently skipped.
7. Mandatory failed or inconclusive controls block progression.
8. Governed configuration paths cannot be modified without authorized review.
9. FCP integrity is verified.
10. Human approval cannot override a failed mandatory technical control.
11. Security applicability cannot be silently removed.
12. Relevant audit and evidence records are traceable.
13. Agent identities cannot modify workflow files or create check results.
14. Required checks are satisfied only by GitHub Actions gatekeeper results.
15. Jobs that execute pull-request code hold no identity credential.
16. Published evidence is append-only.
17. Human Owner approval is enforced through code-owner review on all paths.

Failure of any critical control blocks factory acceptance.

### 08.12.4 Cross-Document Consistency

| ID | Requirement |
|---|---|
| CC-01 | LAB-08 validates, but does not redefine, the LAB-01 architecture |
| CC-02 | LAB-08 preserves LAB-02 governance policies and mandatory controls |
| CC-03 | LAB-08 preserves LAB-03 roles, responsibilities, authority and Approval Points |
| CC-04 | LAB-08 validates the LAB-04 lifecycle and workflow without redefining them |
| CC-05 | LAB-08 validates the canonical LAB-05 Quality Gate catalog and semantics |
| CC-06 | LAB-08 validates LAB-06 configuration and CT-01–CT-20 |
| CC-07 | LAB-08 validates LAB-07 GitHub and CI/CD implementation |
| CC-08 | The D1–D5 binding decisions remain preserved |
| CC-09 | The nine logical engineering roles remain intact |
| CC-10 | Independent QA separation remains enforceable |
| CC-11 | Human approval boundaries remain explicit |
| CC-12 | Evidence and audit records remain traceable and revision-specific |
| CC-13 | LAB-08 does not silently weaken mandatory controls |
| CC-14 | LAB-09 receives a validated and accepted factory baseline |

### 08.12.5 Acceptance Authority

The Human Owner has final acceptance authority for LAB-08.

The decision must be one of:

- ACCEPTED
- ACCEPTED WITH OBSERVATIONS
- REQUIRES REVISION
- REJECTED

The decision must be recorded with its supporting validation report and evidence references.

### 08.12.6 Final Acceptance Statement

LAB-08 is complete when:

1. The approved factory baseline has been identified.
2. Required component validation has been completed.
3. Critical integration contracts have been verified.
4. Mandatory end-to-end scenarios have been executed.
5. Mandatory security and negative tests have passed.
6. Validation evidence is complete, traceable and reviewable.
7. Blocking findings have been resolved and retested.
8. Operational readiness has been assessed.
9. The LAB-09 handover package has been prepared.
10. The Human Owner has formally accepted the validation results.

### 08.12.7 Residual Risks and Evaluation Items

The validation report must state the result for each of the following items carried forward from LAB-06 and LAB-07:

| ID | Item | Required output |
|---|---|---|
| RR-01 | Model API key exposure in the QA assessment job (LAB-07 §07.7.2) | Effectiveness of container isolation, spend limit and rotation; residual risk accepted or further mitigation required |
| RR-02 | Desktop app equivalence to CLI for governed work | Supported or not supported, per 08.3.5 |
| EV-01 | Authoritative publication from interactive QA sessions (LAB-07 §07.7.2) | Recommendation; remains non-authoritative until a LAB-06/LAB-07 revision |
| EV-02 | Packaging FCP as a Claude Code plugin (LAB-06 §06.2.5) | Recommendation based on frontmatter and hook support observed |
| EV-03 | Cost and lead-time impact of QA rerun after branch updates (LAB-07 §07.4.3, item 11) | Measured impact and recommendation |

### 08.12.8 Revision Record

| Version | Date | Summary |
|---|---|---|
| 1.0 | 19 Dec 2026 | Initial baseline. |

**END OF LAB-08**

QuantumSky_Lab – Engineering Software with Discipline, Evidence, and Human Oversight.