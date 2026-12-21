# LAB-05 – QUALITY GATE SPECIFICATION

**Document Type:** Quality Assurance & Engineering Control Specification  
**Document ID:** LAB-05  
**Version:** 1.1  
**Status:** Baseline Specification  
**Owner:** QuangAPL  
**Date:** 19 December 2026  
**Language:** English

## 05.1 – QUALITY GATE CHARTER

### 1. Purpose

This document defines the mandatory quality gates, control dimensions, verification requirements, acceptance conditions, and failure-handling rules governing engineering deliverables within QuantumSky_Lab.

The purpose of the Quality Gate framework is to ensure that engineering outputs satisfy defined quality, correctness, security, reliability, and compliance requirements before progressing to subsequent engineering stages.

Quality Gates establish objective and enforceable conditions for evaluating engineering outcomes.

They prevent incomplete, unverified, insecure, or non-compliant deliverables from progressing merely because an assigned agent declares its work complete.

### 2. Scope

This specification applies to engineering activities and deliverables produced within QuantumSky_Lab, including:

- Requirements and specifications.

- Architecture and technical designs.

- Source code and implementation changes.

- Automated and manual test results.

- Security assessments.

- Documentation.

- Pull requests and integration candidates.

- Release candidates.

- Deployment packages.

- Production releases.

Quality Gates apply according to the type, risk, and lifecycle stage of the work.

Not every gate must apply identically to every task. However, mandatory controls applicable to a given task cannot be skipped without an explicitly authorized and permissible exception.

### 3. Objectives

The Quality Gate framework must achieve the following objectives.

**O1 – Quality Assurance**

Ensure that engineering deliverables satisfy defined acceptance and quality requirements.

**O2 – Defect Prevention**

Identify defects and quality risks as early as practical.

**O3 – Controlled Progression**

Prevent deliverables from progressing when mandatory quality conditions remain unsatisfied.

**O4 – Independent Verification**

Ensure that verification and quality assessment are supported by appropriate evidence and independent review where required.

**O5 – Security Assurance**

Identify and control security risks before affected changes are integrated or released.

**O6 – Consistent Evaluation**

Apply consistent and repeatable quality criteria across engineering projects.

**O7 – Evidence-Based Acceptance**

Require objective evidence rather than unsupported completion claims.

**O8 – Traceability**

Maintain traceability between requirements, implementation, verification, quality findings, and release decisions.

### 4. Quality Gate Principles

#### 4.1 Quality Is a Release Condition

Quality is not merely a reporting activity. It is a condition that must be satisfied before an affected deliverable can progress through mandatory gates.

#### 4.2 Fail-Closed by Default

When a mandatory gate cannot establish that its acceptance conditions are satisfied, the affected workflow must not progress through that gate.

Missing or inconclusive evidence must not be interpreted as successful verification.

#### 4.3 Evidence-Based Evaluation

Every gate result must be supported by relevant and reviewable evidence.

#### 4.4 Risk-Proportionate Controls

The depth of verification may vary according to impact, complexity, and risk.

Mandatory minimum controls must remain applicable.

#### 4.5 Independent Assessment

Quality assessment must preserve the independence requirements defined in LAB-03.

#### 4.6 Separation of Evaluation and Authorization

Passing a Quality Gate does not automatically authorize an action reserved for the Human Owner or another designated authority.

#### 4.7 Technical Enforceability

Mandatory gates must ultimately be enforced through appropriate technical controls and workflow mechanisms.

Agent instructions or conversational acknowledgments alone are insufficient enforcement.

#### 4.8 Continuous Improvement

Gate effectiveness must be monitored and improved using measurable quality evidence.

### 5. Relationship with Other LAB Documents

| **Document**                       | **Relationship with LAB-05**                                               |
|------------------------------------|----------------------------------------------------------------------------|
| LAB-01 – Factory Architecture      | Defines the architectural foundation within which quality controls operate |
| LAB-02 – Engineering Governance    | Establishes governing policies and mandatory control principles            |
| LAB-03 – Agent Organization        | Defines roles and responsibility boundaries for quality activities         |
| LAB-04 – Engineering Workflow      | Defines lifecycle stages and workflow transitions                          |
| LAB-06 – Claude Code Configuration | Implements applicable rules and agent-level quality instructions           |
| LAB-07 – GitHub and CI/CD          | Implements automated enforcement and integration controls                  |
| LAB-08 – Factory Validation        | Verifies that the complete factory can operate effectively                 |
| LAB-09 – Project Onboarding        | Applies the factory's quality-control baseline to new projects             |

LAB-05 defines WHAT quality conditions must be satisfied.

It does not prescribe the detailed technical configuration of the tools used to enforce those conditions.

## 05.2 – QUALITY GATE ARCHITECTURE

### 1. Purpose

This section defines the logical architecture, classification, and organization of Quality Gates within QuantumSky_Lab.

The architecture provides a consistent framework for applying quality controls throughout the engineering lifecycle.

### 2. Quality Gate Definition

A Quality Gate is a mandatory control checkpoint that evaluates whether a deliverable or engineering activity satisfies a defined set of acceptance conditions.

Each Quality Gate must specify:

- Gate identifier.

- Gate name.

- Purpose.

- Applicable deliverables.

- Entry conditions.

- Required quality controls.

- Verification methods.

- Required evidence.

- Acceptance criteria.

- Evaluation authority.

- Failure handling.

- Exit conditions.

A gate must produce an explicit and traceable result.

### 3. Quality Gate Classification

Quality Gates are classified into five categories.

#### 3.1 Specification Gates

Evaluate the completeness, clarity, consistency, and testability of requirements and specifications.

#### 3.2 Architecture Gates

Evaluate architectural correctness, consistency, feasibility, security considerations, and alignment with approved requirements.

#### 3.3 Implementation Gates

Evaluate source-code correctness, maintainability, coding standards, implementation completeness, and technical compliance.

#### 3.4 Verification Gates

Evaluate test coverage, test execution results, independent quality assessment, and security review evidence.

#### 3.5 Release Gates

Evaluate release readiness, unresolved risks, required approvals, deployment conditions, and release evidence.

### 4. Baseline Quality Gate Catalog

QuantumSky_Lab establishes the following baseline Quality Gates.

| **Gate ID** | **Gate Name**               | **Primary Objective**                                                 |
|-------------|-----------------------------|-----------------------------------------------------------------------|
| QG-01       | Specification Quality Gate  | Ensure requirements and acceptance criteria are complete and usable   |
| QG-02       | Architecture Quality Gate   | Ensure the proposed architecture is acceptable                        |
| QG-03       | Implementation Quality Gate | Ensure implementation meets engineering standards                     |
| QG-04       | Testing Quality Gate        | Ensure required testing has been completed successfully               |
| QG-05       | Independent QA Gate         | Ensure independent quality assessment is satisfactory                 |
| QG-05M      | Model Validation Gate       | Ensure AI model and business quality is independently validated (AI products) |
| QG-06       | Security Quality Gate       | Ensure required security controls and assessments are satisfied       |
| QG-07       | Integration Quality Gate    | Ensure changes are safe and acceptable for integration                |
| QG-08       | Release Readiness Gate      | Ensure the release candidate is ready for authorization               |
| QG-09       | Deployment Quality Gate     | Ensure deployment conditions and operational safeguards are satisfied |
| QG-10       | Post-Release Quality Gate   | Confirm post-release stability and required follow-up                 |

These gates form the baseline quality-control catalog.

**This catalog is the single canonical Quality Gate catalog of QuantumSky_Lab.** The LAB-02 gate policy requirements (GATE 01–10) are incorporated into these gates (see the cross-reference in Section 05.3), and the LAB-03 Approval Points (AP-0 to AP-8) are decided on the basis of these gate results. Neither defines a separate gate catalog.

QG-05M applies to every change affecting AI model behavior, features, thresholds, data, or automated decision logic. It is mandatory for CRAI Intel and Fraud Agent.

Projects may introduce additional gates or stricter criteria based on their risk profiles, but cannot remove mandatory baseline controls without an authorized governance change.

### 5. Gate Control Dimensions

Each applicable gate may evaluate one or more of the following dimensions:

1.  Functional correctness.

2.  Requirement compliance.

3.  Architecture consistency.

4.  Code quality.

5.  Test coverage and reliability.

6.  Security.

7.  Performance.

8.  Reliability and resilience.

9.  Maintainability.

10. Documentation completeness.

11. Operational readiness.

12. Traceability and governance compliance.

Not every dimension applies equally to every gate.

### 6. Quality Gate Evaluation Model

Each gate follows a common evaluation model:

```text
GATE ENTRY
   |
INPUT VALIDATION
   |
QUALITY ASSESSMENT
   |
EVIDENCE EVALUATION
   |
RESULT RECORDED (PASS / PASS WITH OBSERVATIONS / FAIL / INCONCLUSIVE / NOT APPLICABLE)
   |
GATE DECISION (binary)
   +---------------------------+
   |                           |
 OPEN                        BLOCKED
 (PASS, PASS WITH           (FAIL, INCONCLUSIVE)
  OBSERVATIONS, justified       |
  NOT APPLICABLE)           REWORK / REASSESSMENT
   |
GATE EXIT
```

INCONCLUSIVE results must not be treated as PASS.

### 7. Gate Result Classification

Every Quality Gate must produce one of the following results:

**PASS**

All mandatory acceptance criteria are satisfied.

**PASS WITH OBSERVATIONS**

All mandatory criteria are satisfied, but non-blocking observations remain documented.

**FAIL**

One or more mandatory acceptance criteria are not satisfied.

**INCONCLUSIVE**

Available evidence is insufficient to establish whether the gate passes.

**NOT APPLICABLE**

The gate is not applicable to the relevant deliverable, based on documented applicability rules.

NOT APPLICABLE must be explicitly justified and must not be used to avoid a mandatory control.

#### 7.1 Gate Decision

Every recorded result is converted into a **binary gate decision**, which is the only value consumed by workflow transitions and technical enforcement (LAB-07 status checks):

| Recorded result | Gate decision |
|---|---|
| PASS | OPEN |
| PASS WITH OBSERVATIONS | OPEN (observations recorded and tracked; non-blocking) |
| NOT APPLICABLE (justified) | OPEN |
| FAIL | BLOCKED |
| INCONCLUSIVE | BLOCKED |
| No result recorded, or result for a different revision | BLOCKED (fail-closed) |

## 05.3 – QUALITY GATE LIFECYCLE MAPPING

### 1. Purpose

This section maps the baseline Quality Gates to the engineering lifecycle defined in LAB-04.

Its purpose is to establish where quality evaluation must occur and what progression conditions must be satisfied before work advances.

LAB-04 remains the authoritative document for lifecycle stages and workflow states.

LAB-05 defines the quality conditions applied at relevant checkpoints.

### 2. Lifecycle Mapping

| **Engineering Lifecycle Stage**    | **Applicable Quality Gate** | **Expected Outcome**                            |
|------------------------------------|-----------------------------|-------------------------------------------------|
| Request and Requirement Definition (S1) | QG-01                  | Approved-quality specification                  |
| Solution Design (S2)               | QG-02                       | Acceptable architecture                         |
| Implementation incl. Self-Test (S4) | QG-03                       | Implementation satisfying engineering standards |
| Testing incl. CI (S5)              | QG-04                       | Successful testing evidence                     |
| Independent Quality Assessment     | QG-05                       | Independent QA acceptance                       |
| Model Validation (AI products)     | QG-05M                      | Independently validated model quality           |
| Security Review                    | QG-06                       | Required security conditions satisfied          |
| Integration & Merge (S6B)          | QG-07                       | Integration-ready changes                       |
| Release Readiness & Staging (S7, S8A) | QG-08                       | Release-ready candidate                         |
| Controlled Release / Canary (S8B)  | QG-09                       | Controlled deployment                           |
| Post-Release Monitoring (S9)       | QG-10                       | Verified post-release outcome                   |

**Cross-reference to LAB-02 and LAB-03.**

| QG | LAB-02 policy requirement | LAB-03 Approval Point |
|---|---|---|
| QG-01 | GATE 01 | AP-1 |
| QG-02 | — | AP-2 |
| QG-03 | GATE 02, GATE 03 | AP-3 |
| QG-04 | GATE 04 | AP-3 |
| QG-05 | GATE 05, GATE 06 | AP-4 |
| QG-05M | Section 5 | AP-4 |
| QG-06 | GATE 04 (security scanning), Section 7 | AP-5 |
| QG-07 | GATE 07 | AP-6 |
| QG-08 | GATE 08 | AP-7 |
| QG-09 | GATE 09 | AP-8 |
| QG-10 | GATE 10 | — |

**Recording AP-1 and AP-2 (ADR-0004).** A specification or architecture document is approved when its front matter has `status: approved`, set by the Human Owner, and the Human Owner's latest decisive review of the pull request is APPROVED for the head commit. `factory/pr-hygiene` checks both; `factory/self-test` and `factory/qa-decision` are NOT APPLICABLE to these document pull requests. Agents cannot set or edit `status: approved` (HK-03).

### 3. Gate Dependencies

The following dependencies establish the baseline progression model.

- QG-01 must pass before implementation proceeds against the relevant approved specification.

- QG-02 must pass before implementation proceeds where architecture approval is required.

- QG-03 must pass before a change is submitted for final testing and review.

- QG-04 must pass before the relevant testing-dependent acceptance activities can complete.

- QG-05 must pass before a deliverable requiring independent QA can be accepted.

- QG-05M must pass before an AI model change can be integrated or released.

- QG-06 must pass before security-sensitive integration or release activities proceed.

- QG-07 must pass before a change is integrated into the protected target. QG-07 requires OPEN decisions from QG-03, QG-04, QG-05, and, where applicable, QG-05M and QG-06, all for the same head commit SHA.

- QG-08 must pass before release authorization is requested.

- QG-09 must pass before the controlled deployment is considered successful.

- QG-10 must complete the applicable post-release assessment.

These dependencies are logical control dependencies, not necessarily a strictly sequential execution schedule.

Independent reviews may run in parallel where sufficient evidence is available.

### 4. Parallel Quality Assessment

The following activities may execute in parallel when their inputs are available:

- Independent QA and security review.

- Documentation review and testing.

- Architecture and security consultation.

- Release preparation and documentation verification.

Parallel execution must not imply that any required gate has been passed prematurely.

A dependent gate must wait until all of its required inputs and prerequisite conditions are satisfied.

### 5. Conditional Applicability

Gate applicability must be determined using:

- Change type.

- Project risk classification.

- Affected system components.

- Security sensitivity.

- Data sensitivity.

- Architectural impact.

- Deployment impact.

- Project-specific governance requirements.

For example, a documentation-only change may not require the full implementation test suite, while still requiring documentation quality and change-integrity checks.

A security-sensitive change may require enhanced security assessment even when its code footprint is small.

### 6. Gate Reassessment

A previously passed gate may require reassessment when:

- Its evaluated deliverable changes materially.

- Relevant requirements change.

- New defects are discovered.

- New security risks are identified.

- Supporting evidence becomes invalid.

- A downstream change invalidates an earlier assumption.

Gate results must be associated with the specific deliverable version or revision that was evaluated.

## 05.4 – GATE ENTRY & EXIT CRITERIA

### 1. Purpose

This section defines the minimum entry and exit conditions for each baseline Quality Gate.

These conditions establish consistent expectations for gate evaluation.

Project-specific acceptance criteria may strengthen the baseline but must not weaken mandatory controls.

### 2. QG-01 – Specification Quality Gate

**Objective:** Ensure that requirements and specifications are sufficiently complete, consistent, and testable before implementation.

**Entry Conditions**

- Relevant requirements have been collected.

- Project scope is identifiable.

- Stakeholders and relevant constraints are known.

- Required context is available.

**Mandatory Controls**

- Requirements are clear and unambiguous.

- Functional requirements are identifiable.

- Relevant non-functional requirements are documented.

- Acceptance criteria are measurable or objectively assessable.

- Dependencies and assumptions are identified.

- Contradictions and unresolved ambiguities are addressed.

- Requirement traceability is established.

- Scope boundaries are explicit.

**Exit Conditions**

- Required specification content is complete.

- Mandatory acceptance criteria are defined.

- No unresolved blocking ambiguity remains.

- Required human approval has been obtained where applicable.

**Expected Evidence:** Approved specification, acceptance criteria, requirement traceability records, and decision records.

### 3. QG-02 – Architecture Quality Gate

**Objective:** Ensure that the proposed architecture is technically coherent and suitable for the approved requirements.

**Entry Conditions**

- Relevant specification has passed QG-01.

- Architectural constraints are available.

- Relevant technical context is available.

**Mandatory Controls**

- Architecture addresses approved requirements.

- Major components and responsibilities are defined.

- Interfaces and dependencies are identified.

- Data flows and relevant trust boundaries are documented.

- Security considerations are addressed.

- Major technical risks are identified.

- Scalability and reliability considerations are evaluated where applicable.

- Architectural decisions are documented.

- Required architecture reviews and approvals are completed.

**Exit Conditions**

- Architecture deliverables satisfy mandatory review criteria.

- Blocking architectural risks are resolved or formally escalated.

- Required architectural approval is recorded.

**Expected Evidence:** Architecture specification, diagrams, interface definitions, risk assessment, and Architecture Decision Records.

### 4. QG-03 – Implementation Quality Gate

**Objective:** Ensure that implementation changes satisfy engineering standards and approved design constraints.

**Entry Conditions**

- Applicable specification and architecture requirements are available.

- Implementation task is authorized.

- Relevant development environment is available.

**Mandatory Controls**

- Implementation aligns with approved requirements.

- Code follows applicable coding standards.

- No known blocking implementation defects remain.

- Relevant unit tests are implemented and pass.

- Static analysis requirements are satisfied where applicable.

- No prohibited secrets or credentials are introduced.

- Error handling is appropriate.

- Relevant dependencies are identified.

- Code changes are sufficiently documented.

- Changes remain within authorized scope.

**Exit Conditions**

- Implementation deliverables are complete.

- Required implementation-level checks pass.

- Relevant evidence is available.

- Changes are ready for the designated testing and review activities.

**Derived Controls (from LAB-02; [M] = machine-checkable, enforced by LAB-07)**

- QG03-C01 [M] One task per branch; branch name follows `ep-<n>/task-<n>-<slug>`.
- QG03-C02 [M] The pull request references its EP-ID and TASK-ID and links the approved specification.
- QG03-C03 [M] Changed lines ≤ approximately 400 (excluding generated and lock files), or a recorded size justification. This is a reviewability threshold: exceeding it without justification fails the check; with justification it passes with an observation.
- QG03-C04 [M] A Self-Test Report is present with the four mandatory sections (SIZE, CLEANUP, HAPPY PATH, EDGE CASES), each non-empty and containing executed commands and observed results.
- QG03-C05 Unused code, imports, functions, and dependencies are removed and reported under CLEANUP (lint findings are [M]).
- QG03-C06 [M] No secrets or credentials are introduced (secret scanning of the diff).
- QG03-C07 [M] Agent-authored commits carry the role and task trailers defined in LAB-06 Section 06.13.

**Expected Evidence:** Source changes, test results, static-analysis reports, change summary, Self-Test Report, and implementation records.

### 5. QG-04 – Testing Quality Gate

**Objective:** Ensure that the required testing has been completed and the results satisfy the applicable acceptance criteria.

**Entry Conditions**

- Implementation has passed QG-03.

- Test requirements and acceptance criteria are available.

- Relevant test environment is operational.

**Mandatory Controls**

- Required test cases are identified.

- Relevant functional tests are executed.

- Relevant integration tests are executed.

- Regression testing is performed where required.

- Non-functional testing is performed where applicable.

- Test results are recorded.

- Failed tests are investigated.

- Blocking defects are resolved or explicitly managed under approved policy.

- Test evidence is traceable to the evaluated change.

**Exit Conditions**

- All mandatory tests have been executed.

- Mandatory test acceptance conditions are satisfied.

- No unresolved blocking test failure remains.

- Test evidence is complete and reviewable.

**Derived Controls**

- QG04-C01 [M] Self-Test Report validation runs first; a missing or empty section stops the pipeline before downstream checks.
- QG04-C02 [M] Applicable build/syntax, lint, type-check, unit-test, and integration-test checks pass. Python baseline: Ruff, Mypy, Pytest; other stacks configure equivalents.
- QG04-C03 [M] Results apply to the pull request's head commit SHA; any new commit invalidates earlier results.
- QG04-C04 Test Engineer integration, regression, and negative-test results are recorded for the same revision.
- QG04-C05 [M] For every service that exposes or consumes an API, contract tests against the versioned API specification (for example OpenAPI) pass for the head SHA; a breaking change to a published contract requires a new contract version and an approved change request.

**Expected Evidence:** Test plan, test cases, execution reports, CI run references, defect records, and coverage information.

### 6. QG-05 – Independent QA Gate

**Objective:** Establish independent confidence that the deliverable satisfies its defined acceptance and quality requirements.

**Entry Conditions**

- Relevant implementation deliverable is available.

- Applicable test evidence is available.

- Approved specifications and acceptance criteria are available.

- Required documentation is accessible.

**Mandatory Controls**

- QA assessment is conducted independently of implementation.

- Requirements compliance is evaluated.

- Acceptance criteria are assessed.

- Test evidence is reviewed.

- Material quality risks are identified.

- Outstanding defects and observations are documented.

- Required rework is identified.

- Findings are traceable.

**Exit Conditions**

- Independent QA assessment is complete.

- Result is PASS or PASS WITH OBSERVATIONS.

- No unresolved mandatory quality blocker remains.

- Assessment evidence is recorded.

**Derived Controls**

- QG05-C01 [M] The QA verdict record names a commit SHA equal to the pull request's head SHA.
- QG05-C02 [M] An evidence manifest exists on the protected evidence branch at `evidence/<EP-ID>/<SHA>/manifest.yaml` (LAB-06 §06.13) containing every LAB-02 Gate 06 field: EP and feature ID, full SHA, CI reference, QA verdict, test cases and outcomes, reproduction steps, screenshots and logs, environment and browser, viewports where applicable, test-data identification, known limitations and untested scenarios.
- QG05-C03 [M] Independent QA has no write access to the deliverable: its evidence is published only by the QA identity, only to the evidence branch, and the QA identity cannot push to source branches.
- QG05-C04 [M] The QA verdict is attributed to the `independent-qa` role and to a different session from the implementing Developer.
- QG05-C05 A FAIL report identifies the issue, expected behavior, actual behavior, reproduction steps, and tested SHA.
- QG05-C06 The application was operated at the candidate revision where feasible, including desktop and mobile interfaces where relevant.
- QG05-C07 Evidence contains no unprotected sensitive customer data.

**Expected Evidence:** Independent QA report, evidence manifest, findings, acceptance assessment, and reassessment records where applicable.

### 6A. QG-05M – Model Validation Gate

**Objective:** Establish independent confidence that an AI model or agent produces acceptable business outcomes (LAB-02 Section 5). Software QA PASS does not establish Model Quality PASS.

**Entry Conditions**

- The change affects model behavior, features, thresholds, training or validation data, or automated decision logic.
- Project-specific model quality thresholds have been approved by the Human Owner before evaluation.
- Independently governed validation datasets are available.

**Mandatory Controls**

- Training and validation data are separated; validation data are independently governed.
- Model, code, and dataset versions are recorded.
- Applicable measures (for example precision, recall, false-positive rate, false-negative rate, detection latency, drift, data quality, decision consistency) are evaluated against the approved thresholds.
- For identity-verification (eKYC) and biometric components, the measures include at least: false acceptance rate (FAR) and false rejection rate (FRR) at the approved operating threshold; presentation-attack detection error rates (APCER and BPCER, in the sense of ISO/IEC 30107-3); and document-recognition field accuracy. Results are reported per relevant population segment where the validation data allow it.
- Precision and recall are not presented as real-time ground-truth measures where labels are delayed or unavailable.
- Known limitations and failure modes are documented.
- Evaluation results are preserved and reproducible.
- For high-impact functionality, independent human review is performed.

**Derived Controls**

- QG05M-C01 [M] A model validation report exists on the evidence branch at `evidence/<EP-ID>/<SHA>/model-validation.yaml` naming the model version, dataset versions, metrics, thresholds, and result.
- QG05M-C02 [M] The reported result meets every approved threshold, or the gate is BLOCKED.

**Exit Conditions**

- Validation is complete and recorded for the evaluated revision.
- All approved thresholds are met, or the gate is BLOCKED.
- Required human review is recorded for high-impact functionality.

**Expected Evidence:** Model validation report, dataset and model version records, evaluation outputs, and documented limitations.

### 7. QG-06 – Security Quality Gate

**Objective:** Ensure that applicable security requirements and risk controls are satisfied.

**Entry Conditions**

- Relevant deliverable and security context are available.

- Applicable security requirements are identifiable.

- Required security review scope is established.

**Mandatory Controls**

- Relevant security-sensitive changes are reviewed.

- Authentication and authorization considerations are evaluated.

- Access-control boundaries are assessed.

- Sensitive data handling is reviewed.

- Secrets and credentials are protected.

- Relevant dependency risks are assessed.

- Security scanning or testing is performed where required.

- Security findings are classified and recorded.

- Mandatory security blockers are resolved.

**Exit Conditions**

- Required security assessment is complete.

- No unresolved mandatory security blocker remains.

- Required remediation has been verified.

- Security review evidence is recorded.

- Any permitted residual-risk acceptance follows the designated authority process.

**Derived Controls**

- QG06-C01 [M] Secret scanning and dependency/vulnerability scanning pass under the applicable policy for the head SHA.
- QG06-C02 [M] Every container image built from the change is scanned for known vulnerabilities by its image digest; findings above the project's approved severity threshold block the gate unless a recorded risk acceptance exists.
- QG06-C03 [M] A software bill of materials (SBOM) is generated for every container image and stored with the evidence for the head SHA.
- QG06-C04 [M] Where the change is security-relevant (applicability file), a Security Reviewer assessment is recorded for the head SHA.
- QG06-C05 Container images follow the factory baseline: pinned base images, non-root runtime user, no secrets in image layers.

**Expected Evidence:** Security review report, scan results (code, dependencies, container images), SBOMs, findings, remediation records, and risk decisions.

### 8. QG-07 – Integration Quality Gate

**Objective:** Ensure that a change is suitable for integration into its designated target.

**Entry Conditions**

- Relevant change is ready for integration review.

- QG-03 has passed.

- Required QG-04, QG-05, and QG-06 results are available according to applicability.

- Required review evidence is accessible.

**Mandatory Controls**

- Change scope is consistent with the approved task.

- Required reviews are completed.

- Required automated checks pass.

- Protected integration requirements are satisfied.

- No unresolved mandatory defect or security blocker remains.

- Merge conflicts are resolved.

- Required approval is available.

- The target branch and change revision are identifiable.

**Exit Conditions**

- Integration acceptance conditions are satisfied.

- Required merge authorization is established.

- Integration can proceed through the authorized mechanism.

**Derived Controls**

- QG07-C01 [M] Pull request required; direct pushes and force-pushes to protected branches blocked.
- QG07-C02 [M] Required status checks: self-test, CI, QA decision, security (where applicable), model validation (where applicable). All refer to the head SHA.
- QG07-C03 [M] Stale approvals are dismissed when new commits are pushed.
- QG07-C04 [M] At least one approval from the Human Owner's account, which must not be the pull-request author; CODEOWNERS assigns all paths, including the governed paths, to the Human Owner (LAB-07 §07.4.5).
- QG07-C05 [M] The branch is up to date with the target and free of conflicts.

**Expected Evidence:** Pull request, review records, CI results, gate results, and merge authorization.

### 9. QG-08 – Release Readiness Gate

**Objective:** Ensure that a release candidate satisfies the defined quality and operational readiness conditions.

**Entry Conditions**

- Relevant changes have been integrated.

- Required integration controls have passed.

- Release candidate is identifiable.

- Required release documentation is available.

**Mandatory Controls**

- Release scope is defined.

- Required test results are available.

- Independent QA acceptance is recorded where applicable.

- Security clearance is recorded where applicable.

- Known defects and residual risks are documented.

- Release notes are prepared.

- Deployment dependencies are identified.

- Rollback or recovery arrangements are documented where required.

- Required approvals are available.

**Exit Conditions**

- Mandatory release readiness conditions are satisfied.

- No unresolved release-blocking issue remains.

- Release readiness is formally recorded.

- Required release authorization can be requested.

**Derived Controls (includes staging, LAB-02 Gate 08)**

- QG08-C01 The release candidate is identified by tag or artifact ID built from a merged commit.
- QG08-C02 The candidate is deployed to a production-like staging environment with new features disabled by default through feature flags where applicable, using authorized test accounts.
- QG08-C03 All critical business workflows pass on staging and the results are recorded, including database, API, configuration, permission, and integration checks.
- QG08-C04 [M] Staging acceptance (AP-7) is recorded by the Human Owner / Product Owner through the protected-environment approval mechanism.
- QG08-C05 A rollback plan is documented.

**Expected Evidence:** Release readiness report, release notes, staging results, test and review summaries, risk records, and approval requests.

### 10. QG-09 – Deployment Quality Gate

**Objective:** Ensure that deployment is performed under controlled and verified conditions.

**Entry Conditions**

- Release candidate has passed QG-08.

- Required release authorization has been obtained.

- Target environment is identified.

- Deployment plan is available.

**Mandatory Controls**

- Deployment artifact is identifiable and traceable.

- Target environment is correct.

- Required configuration is validated.

- Required secrets and credentials are handled securely.

- Deployment prerequisites are satisfied.

- Monitoring and recovery arrangements are available.

- Deployment authorization is verified.

- Deployment results are recorded.

**Exit Conditions**

- Deployment activity is completed through the authorized process.

- Deployment outcome is verified.

- Required operational evidence is recorded.

- Failed deployment conditions trigger the appropriate recovery process.

**Derived Controls (includes canary, LAB-02 Gate 09)**

- QG09-C01 A project release plan defines the initial exposure group, expansion stages, quantitative success thresholds, monitoring period, rollback triggers, and rollback owner.
- QG09-C02 [M] Production deployment requires protected-environment approval by the Human Owner (AP-8); each exposure expansion step is separately authorized.
- QG09-C03 For financial risk and fraud-detection functionality, Shadow Mode is applied before decisions affect real transactions or customers, or a justified alternative is recorded by the Human Owner.
- QG09-C04 [M] Only artifacts built from merged, tagged commits may be deployed.

**Expected Evidence:** Deployment record, artifact identity, environment details, exposure-stage results, deployment logs, and post-deployment verification results.

### 11. QG-10 – Post-Release Quality Gate

**Objective:** Confirm that the released system satisfies applicable post-release expectations.

**Entry Conditions**

- Deployment has completed.

- Relevant monitoring and operational evidence is available.

- Post-release observation criteria are defined.

**Mandatory Controls**

- Application availability is assessed.

- Critical functionality is verified.

- Relevant errors and incidents are reviewed.

- Performance and reliability indicators are evaluated where applicable.

- Security alerts are reviewed.

- Release-related defects are identified.

- Required follow-up actions are recorded.

**Exit Conditions**

- Post-release assessment is complete.

- No unresolved critical release-related issue remains without an appropriate response.

- Required corrective actions are assigned.

- Post-release outcome is recorded.

**Derived Controls**

- QG10-C01 Monitoring covers, where applicable: availability, API latency, CPU and memory, application errors, security events, customer-reported defects, model performance, and data or model drift.
- QG10-C02 Alerts reach the designated responsible person through an approved channel.
- QG10-C03 Incidents are recorded, investigated, and linked to the related release.

**Expected Evidence:** Monitoring reports, smoke-test results, incident records, operational observations, and post-release assessment.

## 05.5 – QUALITY STANDARDS & CONTROL DIMENSIONS

### 1. Purpose

This section defines the quality dimensions and minimum control expectations applicable to engineering deliverables.

The controls provide a consistent quality baseline across projects while allowing project-specific requirements to strengthen the standard.

### 2. Functional Correctness

The deliverable must:

- Implement approved functional requirements.

- Produce expected outputs for defined inputs.

- Handle relevant edge cases.

- Respect specified business rules.

- Avoid unintended behavior.

- Satisfy applicable acceptance criteria.

### 3. Requirement Compliance

The deliverable must:

- Maintain traceability to approved requirements.

- Avoid unauthorized scope changes.

- Address mandatory requirements.

- Document justified deviations.

- Provide evidence for requirement satisfaction.

### 4. Architecture Consistency

The deliverable must:

- Follow approved architectural decisions.

- Respect component boundaries.

- Use approved interfaces and dependencies.

- Preserve relevant architectural constraints.

- Document material architectural deviations.

### 5. Code Quality

Applicable implementation changes must be evaluated for:

- Readability.

- Maintainability.

- Modularity.

- Appropriate abstraction.

- Error handling.

- Consistent coding conventions.

- Avoidance of unnecessary complexity.

- Dependency management.

- Appropriate comments and documentation.

### 6. Testing Quality

Testing must provide sufficient confidence that:

- Relevant behavior is validated.

- Critical paths are covered.

- Regression risks are assessed.

- Defects are identified and recorded.

- Test outcomes are reproducible where practical.

- Test evidence corresponds to the evaluated revision.

Test coverage percentages must be established according to project risk and context rather than treated as universally sufficient proof of quality.

### 7. Security

Applicable deliverables must address:

- Authentication.

- Authorization.

- Input validation.

- Output handling.

- Data protection.

- Secret management.

- Dependency security.

- Error and exception handling.

- Logging and sensitive-data exposure.

- Relevant threat scenarios.

Mandatory security requirements must be satisfied regardless of whether a project has achieved other quality targets.

### 8. Performance

Performance requirements must be evaluated where relevant.

Possible controls include:

- Response-time expectations.

- Throughput.

- Resource consumption.

- Scalability.

- Latency.

- Load behavior.

- Capacity limitations.

Project-specific performance thresholds must be defined before acceptance.

### 9. Reliability and Resilience

Applicable deliverables must be evaluated for:

- Failure handling.

- Recovery behavior.

- Fault tolerance.

- Data consistency.

- Retry behavior.

- Availability requirements.

- Graceful degradation.

### 10. Maintainability

The engineering output must be sufficiently understandable and maintainable.

Evaluation may include:

- Code structure.

- Dependency clarity.

- Documentation.

- Testability.

- Modularity.

- Technical debt.

- Change impact.

### 11. Documentation Completeness

Documentation must be:

- Accurate.

- Consistent with the implementation.

- Sufficient for relevant users and maintainers.

- Traceable to applicable decisions.

- Updated when material changes occur.

### 12. Operational Readiness

Where applicable, operational readiness must consider:

- Deployment prerequisites.

- Configuration.

- Monitoring.

- Logging.

- Backup and recovery.

- Rollback.

- Incident handling.

- Operational documentation.

### 13. Traceability and Governance Compliance

Material engineering deliverables must be traceable to:

- The originating task.

- Relevant approved requirements.

- Applicable architecture.

- Source changes.

- Verification evidence.

- Quality assessments.

- Security findings.

- Required approvals.

- Release records.

### 14. Project-Specific Quality Profiles

Projects may define additional quality profiles according to their risk and operational characteristics.

Examples include:

- Standard application profile.

- Security-sensitive application profile.

- Data-intensive system profile.

- High-availability system profile.

- Regulated or compliance-sensitive system profile.

A project-specific profile may strengthen baseline controls but must not silently weaken mandatory factory-level controls.

## 05.6 – VERIFICATION & EVIDENCE SPECIFICATION

### 1. Purpose

This section defines the verification principles and evidence requirements necessary to demonstrate that Quality Gate acceptance criteria have been satisfied.

### 2. Evidence Principles

Quality evidence must be:

- Relevant to the gate being evaluated.

- Traceable to the deliverable.

- Sufficient to support the conclusion.

- Accurate and reviewable.

- Associated with the applicable revision or version.

- Preserved according to applicable retention requirements.

An assertion without supporting evidence is not sufficient for a mandatory quality gate.

### 3. Evidence Categories

#### 3.1 Specification Evidence

- Approved requirements.

- Acceptance criteria.

- Requirement traceability.

- Clarification records.

- Scope decisions.

#### 3.2 Architecture Evidence

- Architecture documents.

- Diagrams.

- Interface specifications.

- Architecture Decision Records.

- Risk assessments.

#### 3.3 Implementation Evidence

- Source-code changes.

- Pull requests.

- Unit-test results.

- Static-analysis reports.

- Build results.

- Dependency information.

#### 3.4 Testing Evidence

- Test plans.

- Test cases.

- Execution logs.

- Test reports.

- Defect records.

- Coverage reports.

#### 3.5 QA Evidence

- Independent QA reports.

- Acceptance assessments.

- Quality findings.

- Reassessment records.

#### 3.6 Security Evidence

- Security review reports.

- Vulnerability scan results.

- Security test results.

- Risk assessments.

- Remediation evidence.

#### 3.7 Release Evidence

- Release readiness reports.

- Release notes.

- Approval records.

- Deployment records.

- Monitoring results.

- Recovery or rollback records.

### 4. Verification Methods

The organization may use the following verification methods:

**Inspection**

Reviewing documents, source code, configurations, and other deliverables.

**Analysis**

Evaluating technical properties, consistency, risks, and design characteristics.

**Automated Testing**

Executing automated checks to verify expected behavior and constraints.

**Manual Testing**

Performing human or agent-assisted validation where automation is insufficient.

**Static Analysis**

Evaluating source code or artifacts without executing the application.

**Dynamic Testing**

Evaluating behavior during execution.

**Independent Review**

Assessing deliverables separately from their production activities.

**Operational Observation**

Evaluating the behavior of a deployed system using operational evidence.

The verification method must be appropriate to the quality characteristic being evaluated.

### 5. Evidence Record

Every mandatory gate evaluation should produce a structured evidence record.

Example:

```yaml
gate_evidence:
  gate_id: QG-04
  project_id: PROJECT-001
  ep_id: EP-0001
  task_id: TASK-001
  deliverable:
    name: application
    revision: <full-commit-sha>
  evaluation:
    result: PASS
    gate_decision: OPEN
    evaluated_by: Test_Engineer
    evaluated_at: <ISO-8601 timestamp>
  criteria:
    - criterion_id: QG04-C01
      result: PASS
      evidence_reference: test-report-001
    - criterion_id: QG04-C02
      result: PASS
      evidence_reference: test-report-002
  findings: []
  decision_reference: GATE-DECISION-001
```

The exact data format may be implemented through the mechanisms defined in LAB-06 and LAB-07.

### 6. Evidence Validity

Evidence must be reassessed when:

- The evaluated revision changes materially.

- The evidence is incomplete or corrupted.

- The test environment is invalid.

- The verification method is inappropriate.

- The evidence no longer reflects the current deliverable.

- Relevant assumptions have changed.

### 7. Evidence Integrity

Evidence records must not be silently altered to make a failed gate appear successful.

Corrections must preserve the relevant history and identify the updated evidence.

### 8. Verification Independence

Where independent verification is mandatory:

- The evaluator must be identifiable.

- The evaluation scope must be clear.

- The evidence must be accessible.

- Findings must be recorded.

- Reassessment must be distinguishable from the original assessment.

## 05.7 – FAILURE, EXCEPTION & WAIVER MANAGEMENT

### 1. Purpose

This section defines how failed, blocked, inconclusive, and exceptional Quality Gate outcomes are managed.

The objective is to prevent unresolved quality issues from being hidden, ignored, or bypassed.

### 2. Gate Failure Conditions

A Quality Gate fails when:

- A mandatory acceptance criterion is not satisfied.

- A required verification activity fails.

- A blocking defect remains unresolved.

- A mandatory security requirement is violated.

- Required evidence is missing.

- A deliverable materially deviates from approved requirements.

- A required independent assessment rejects the deliverable.

- An unauthorized action invalidates the evaluation.

### 3. Failure Classification

| **Severity** | **Description**                                                   | **Required Response**                                 |
|--------------|-------------------------------------------------------------------|-------------------------------------------------------|
| Critical     | Severe security, safety, data-integrity, or system-integrity risk | Immediate block and escalation                        |
| High         | Major functional, security, or operational failure                | Block affected progression and prioritize remediation |
| Medium       | Material defect with bounded impact                               | Remediation before applicable acceptance              |
| Low          | Minor non-blocking issue                                          | Document and manage according to project policy       |

Severity must be based on actual or reasonably assessed impact, not merely the number of findings.

### 4. Failure Handling Process

A failed gate must follow this process:

1.  Record the failed criteria.

2.  Identify the affected deliverable and revision.

3.  Classify severity and impact.

4.  Notify the responsible role.

5.  Block affected progression where required.

6.  Define corrective actions.

7.  Execute remediation.

8.  Submit updated evidence.

9.  Reassess the affected criteria.

10. Record the final outcome.

The Engineering Orchestrator coordinates the workflow but cannot change a failed result into PASS without valid reassessment evidence from the appropriate evaluator.

### 5. Rework Requirements

Rework must:

- Address the identified findings.

- Preserve the relationship to the original task.

- Identify the revised deliverable.

- Include updated verification evidence.

- Trigger reassessment of affected gates.

A change to one component may require reassessment of other gates when it affects previously accepted assumptions or evidence.

### 6. Exception Management

An exception is a formally authorized deviation from a normally applicable requirement or control.

An exception request must identify:

- Exception identifier.

- Affected gate and criterion.

- Reason for the request.

- Business or technical justification.

- Risk and impact assessment.

- Compensating controls.

- Duration or expiration.

- Responsible owner.

- Required approval.

- Review and closure conditions.

### 7. Waiver Management

A waiver is an explicit authorization not to satisfy a specified requirement when the governing policy permits such a waiver.

Waivers must:

- Be explicitly authorized by the appropriate authority.

- Be documented.

- Be limited in scope.

- Include risk assessment.

- Include compensating controls where applicable.

- Have a defined validity period.

- Be reviewed and closed.

A waiver must not be inferred from silence, informal conversation, or a task's progression to a later state.

### 8. Non-Waivable Controls

The following controls are non-waivable through ordinary Quality Gate exception procedures:

- Legal and regulatory obligations.

- Non-negotiable security and safety requirements.

- Mandatory Human Owner authorization.

- Mandatory separation-of-duties requirements.

- Required auditability and traceability where mandated by governance.

- Technical restrictions designated as non-bypassable by the governing policy.

Any proposed change to these controls must follow the appropriate higher-level governance process.

### 9. Inconclusive Results

An INCONCLUSIVE result must be treated as a blocked evaluation for any mandatory gate.

The responsible role must identify the missing evidence or unresolved uncertainty.

The gate may be reassessed only when sufficient evidence becomes available.

### 10. Emergency Handling

Emergency work may require an accelerated engineering process.

However, emergency handling does not automatically eliminate mandatory quality, security, authorization, or traceability requirements.

The emergency process must define:

- The emergency justification.

- Authorized decision-maker.

- Minimum required controls.

- Temporary restrictions.

- Verification requirements.

- Recovery and rollback conditions.

- Post-emergency review.

Emergency actions must be documented and reviewed after the immediate situation is controlled.

## 05.8 – GATE OWNERSHIP & DECISION RULES

### 1. Purpose

This section defines the organizational responsibility for evaluating Quality Gates and the rules governing gate decisions.

LAB-03 remains authoritative for the complete role definitions and responsibility boundaries.

LAB-05 applies those responsibilities specifically to quality-control activities.

### 2. Gate Evaluation Responsibilities

| **Quality Gate**             | **Primary Evaluator**                                | **Supporting Roles**                                        |
|------------------------------|------------------------------------------------------|-------------------------------------------------------------|
| QG-01 Specification Quality  | Spec Analyst                                         | Solution Architect, Independent QA                          |
| QG-02 Architecture Quality   | Solution Architect                                   | Spec Analyst, Security Reviewer                             |
| QG-03 Implementation Quality | Developer and designated technical checks            | Test Engineer, Solution Architect                           |
| QG-04 Testing Quality        | Test Engineer                                        | Developer, Independent QA                                   |
| QG-05 Independent QA         | Independent QA                                       | Test Engineer, relevant specialists                         |
| QG-05M Model Validation      | Independent QA (model validation); Human Owner approves thresholds | Solution Architect, Test Engineer, independent human reviewer for high-impact functionality |
| QG-06 Security Quality       | Security Reviewer                                    | Solution Architect, Developer                               |
| QG-07 Integration Quality    | Designated reviewers and technical enforcement       | Developer, Test Engineer, Independent QA, Security Reviewer |
| QG-08 Release Readiness      | Release Manager                                      | Independent QA, Security Reviewer, Test Engineer            |
| QG-09 Deployment Quality     | Authorized deployment process and Release Manager    | Engineering Orchestrator, relevant technical operators      |
| QG-10 Post-Release Quality   | Release Manager and designated operational evaluator | Test Engineer, Security Reviewer, Documentation Engineer    |

The Engineering Orchestrator coordinates gate scheduling and workflow progression.

It does not replace the evaluator or authority assigned to a gate.

### 3. Human Approval Boundaries

Human approval remains required wherever LAB-03, LAB-02, or project-specific governance reserves a decision for the Human Owner.

Examples include:

- Critical architecture approval.

- Material scope changes.

- Governance exceptions.

- Reserved risk acceptance.

- Designated merge authorization.

- Designated production release authorization.

A gate PASS is a quality assessment result, not a substitute for these approvals.

### 4. Gate Decision Rules

#### 4.1 PASS

A gate may pass only when all mandatory acceptance criteria are satisfied and sufficient evidence is available.

#### 4.2 PASS WITH OBSERVATIONS

A gate may pass with observations only when remaining findings are explicitly non-blocking under the applicable policy.

#### 4.3 FAIL

A gate must fail when one or more mandatory criteria are not satisfied.

#### 4.4 INCONCLUSIVE

A gate must be inconclusive when evidence is insufficient for a reliable decision.

#### 4.5 NOT APPLICABLE

A gate may be marked NOT APPLICABLE only when its applicability conditions are not met and the justification is recorded.

### 5. Decision Integrity

No role may:

- Change a gate result without appropriate reassessment.

- Suppress mandatory findings.

- Treat missing evidence as successful evidence.

- Authorize progression outside its authority.

- Override technical enforcement through conversational instructions.

- Approve its own work where independent evaluation is mandatory.

### 6. Gate Result and Workflow Transition

A gate result must be communicated to the workflow defined in LAB-04.

The workflow may progress only when:

1.  The gate result satisfies the required acceptance condition.

2.  Required evidence is recorded.

3.  Required approvals are obtained.

4.  Technical enforcement conditions are satisfied.

The detailed workflow state transitions remain governed by LAB-04.

## 05.9 – QUALITY METRICS & CONTINUOUS IMPROVEMENT

### 1. Purpose

This section defines how Quality Gate effectiveness is measured and how quality-control practices are improved over time.

The objective is to evaluate not only whether gates are executed, but whether they meaningfully reduce engineering risk and improve deliverable quality.

### 2. Quality Measurement Principles

Metrics must be:

- Relevant to engineering outcomes.

- Consistent over time.

- Based on reliable evidence.

- Interpreted in context.

- Resistant to manipulation.

- Used for improvement rather than merely activity reporting.

Metrics must not encourage bypassing controls or suppressing quality findings.

### 3. Core Quality Metrics

#### 3.1 Gate Pass Rate

Measures the proportion of evaluated gates that pass.

`Gate Pass Rate = Passed Gates / Evaluated Gates × 100%`

PASS WITH OBSERVATIONS may be reported separately.

#### 3.2 First-Pass Yield

Measures the proportion of deliverables that pass the applicable gate on their first evaluation.

`First-Pass Yield = Deliverables Passing First Evaluation / Deliverables Initially Evaluated × 100%`

#### 3.3 Defect Escape Rate

Measures defects discovered after the relevant quality-control stage relative to the total defects identified within the defined measurement scope.

`Defect Escape Rate = Post-Gate Defects / All Defects in Measurement Scope × 100%`

The measurement scope and defect severity rules must be defined consistently.

#### 3.4 Rework Rate

Measures the proportion of deliverables requiring rework after evaluation.

#### 3.5 Security Finding Rate

Measures the frequency and severity of security findings across evaluated deliverables.

#### 3.6 Evidence Completeness

Measures the proportion of mandatory gate evaluations containing all required evidence.

#### 3.7 Gate Cycle Time

Measures the time required to complete a gate evaluation.

#### 3.8 Gate Reopen Rate

Measures the frequency with which previously passed gates require reassessment because of newly identified issues or invalidated evidence.

### 4. Role of Quality Metrics

Quality metrics may be used to:

- Identify recurring defect patterns.

- Detect ineffective quality controls.

- Evaluate test coverage effectiveness.

- Identify security weaknesses.

- Improve acceptance criteria.

- Reduce unnecessary rework.

- Improve engineering workflow efficiency.

- Identify training or instruction gaps.

- Improve technical enforcement.

### 5. Continuous Improvement Cycle

The organization follows a continuous improvement cycle:

```text
MEASURE -> ANALYZE -> IDENTIFY IMPROVEMENTS -> IMPLEMENT IMPROVEMENTS
        -> VALIDATE EFFECTIVENESS -> STANDARDIZE -> (back to MEASURE)
```

### 6. Quality Review

Periodic quality reviews should examine:

- Gate effectiveness.

- Repeated failure patterns.

- Defect escape trends.

- Security findings.

- Evidence completeness.

- False-positive and false-negative assessments.

- Gate cycle time.

- Exception and waiver frequency.

- Unnecessary control duplication.

### 7. Quality Standard Changes

Changes to mandatory Quality Gate criteria must be:

- Documented.

- Justified.

- Reviewed for impact.

- Approved by the appropriate authority.

- Communicated to affected projects.

- Reflected in relevant technical enforcement specifications.

A change to mandatory factory-level quality standards must not be introduced solely through an informal agent instruction.

### 8. Continuous Improvement Invariant

Quality improvement must strengthen engineering outcomes and control effectiveness.

It must not weaken mandatory controls merely to improve reported pass rates or reduce evaluation time.

## 05.10 – ACCEPTANCE CRITERIA

### 1. Purpose

This section defines the conditions under which LAB-05 may be accepted as the baseline Quality Gate Specification for QuantumSky_Lab.

Acceptance confirms that the mandatory quality-control framework is sufficiently defined for subsequent technical configuration and enforcement.

### 2. Structural Acceptance Criteria

| **ID** | **Acceptance Criterion**                                              | **Expected Evidence** |
|--------|-----------------------------------------------------------------------|-----------------------|
| AC-01  | Quality gate purpose and scope are defined                            | Section 05.1          |
| AC-02  | Quality gate architecture and classification are established          | Section 05.2          |
| AC-03  | Baseline quality gates are mapped to the engineering lifecycle        | Section 05.3          |
| AC-04  | Entry and exit criteria are defined for all baseline gates            | Section 05.4          |
| AC-05  | Quality dimensions and control standards are documented               | Section 05.5          |
| AC-06  | Verification methods and evidence requirements are defined            | Section 05.6          |
| AC-07  | Failure, exception, and waiver processes are established              | Section 05.7          |
| AC-08  | Gate ownership and decision rules are defined                         | Section 05.8          |
| AC-09  | Quality metrics and continuous improvement mechanisms are established | Section 05.9          |
| AC-10  | Acceptance criteria are documented                                    | Section 05.10         |

### 3. Mandatory Gate Acceptance Criteria

The following conditions are mandatory:

**GA-01 – Explicit Gate Definition**

Every baseline Quality Gate has a unique identifier, purpose, evaluation scope, and acceptance conditions.

**GA-02 – Complete Gate Catalog**

All eleven baseline Quality Gates (QG-01 to QG-10 and QG-05M) are defined.

**GA-03 – Lifecycle Alignment**

Gate applicability and dependencies are consistent with LAB-04.

**GA-04 – Objective Acceptance Criteria**

Every mandatory gate has explicit and assessable acceptance criteria.

**GA-05 – Evidence Requirements**

Every mandatory gate requires appropriate evidence.

**GA-06 – Fail-Closed Behavior**

Failed or inconclusive mandatory gates block affected workflow progression.

**GA-07 – Independent Verification**

Independent QA and security review requirements preserve the role boundaries defined in LAB-03.

**GA-08 – Controlled Exceptions**

Exceptions and waivers follow explicit authority, documentation, and review requirements.

**GA-09 – Human Approval Integrity**

Quality Gate results do not replace required Human Owner authorization.

**GA-10 – Technical Enforceability**

Mandatory quality controls can be translated into enforceable technical mechanisms.

### 4. Cross-Document Consistency Criteria

LAB-05 must be reviewed against the following documents:

- LAB-01 – Factory Architecture.

- LAB-02 – Engineering Governance.

- LAB-03 – Agent Organization.

- LAB-04 – Engineering Workflow.

The consistency review must confirm that:

1.  Quality Gates do not redefine organizational roles.

2.  Gate ownership is consistent with LAB-03.

3.  Workflow stages and transitions are consistent with LAB-04.

4.  Quality requirements do not conflict with governance policies in LAB-02.

5.  Technical enforcement requirements remain compatible with LAB-01.

6.  Human approval boundaries remain explicit.

7.  Independent QA remains independent.

8.  Security controls are not weakened by workflow convenience.

9.  Gate results are traceable to the relevant deliverable revision.

10. No mandatory gate can be bypassed through informal communication.

### 5. Required Deliverables

LAB-05 must provide:

- Quality Gate Charter.

- Quality Gate Architecture.

- Baseline Quality Gate Catalog.

- Lifecycle Mapping.

- Gate Entry and Exit Criteria.

- Quality Standards and Control Dimensions.

- Verification and Evidence Specification.

- Failure, Exception, and Waiver Management Rules.

- Gate Ownership and Decision Rules.

- Quality Metrics and Improvement Framework.

- Acceptance Criteria.

### 6. Acceptance Decision

The Human Owner is the final authority for accepting LAB-05.

Acceptance outcomes:

**ACCEPTED**

All mandatory acceptance conditions are satisfied.

**ACCEPTED WITH OBSERVATIONS**

All mandatory conditions are satisfied, but non-blocking improvements remain.

**REQUIRES REVISION**

One or more mandatory conditions are incomplete or inconsistent.

**REJECTED**

The specification contains fundamental quality-control or governance deficiencies.

### 7. Completion Invariant

LAB-05 is complete only when the organization can answer the following questions:

1.  What Quality Gates exist?

2.  Why does each gate exist?

3.  When does each gate apply?

4.  What conditions must be satisfied to enter and exit each gate?

5.  What quality dimensions are evaluated?

6.  What verification methods are required?

7.  What evidence must be retained?

8.  What happens when a gate fails?

9.  Who evaluates and decides each gate outcome?

10. How are quality-control effectiveness and improvements measured?

### 8. Revision Record

| Version | Date | Summary |
|---|---|---|
| 1.0 | 19 Dec 2026 | Initial baseline. |
| 1.1 | 21 Dec 2026 | ADR-0004 (lifecycle document pull requests): AP-1/AP-2 recording rule |

**END OF LAB-05**

**Document Status:** Baseline Quality Gate Specification

**Governing Principle:**

No engineering deliverable may progress through a mandatory Quality Gate without satisfying its applicable acceptance criteria and providing sufficient supporting evidence.

Quality Gate success does not replace required human authorization or technical enforcement.

**Relationship to Other LAB Documents:**

LAB-05 defines WHAT quality conditions must be satisfied, WHEN those conditions are evaluated, WHAT evidence is required, and HOW gate outcomes are determined.

The detailed workflow remains governed by LAB-04. Organizational responsibilities remain governed by LAB-03. Technical implementation and automated enforcement are specified in LAB-06 and LAB-07.
