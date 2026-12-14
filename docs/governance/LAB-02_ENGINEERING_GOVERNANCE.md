# LAB-02 – ENGINEERING GOVERNANCE FRAMEWORK

**Document ID:** LAB-02  
**Document Title:** Engineering Governance Framework  
**Version:** 1.0  
**Status:** DRAFT FOR APPROVAL  
**Owner:** QuangAPL  
**Repository:** ClaudeCoding_LAB  
**Reference:** SEGDP – AI Software Engineering Governance & Delivery Protocol v1.0

---

## 1. PURPOSE AND SCOPE

### 1.1 Purpose

This document establishes the mandatory governance framework for all software engineering activities performed through ClaudeCoding_LAB.

It defines:

- Engineering authority and accountability.
- Roles and separation of responsibilities.
- Mandatory engineering quality gates.
- Specification and change management.
- Development and self-testing requirements.
- Independent quality assurance.
- Evidence and traceability requirements.
- Merge, staging, release, and monitoring controls.
- Technical enforcement and exception management.

The objective is to ensure that AI-assisted software engineering produces software that is specified, implemented, tested, independently verified, traceable, and safely delivered.

### 1.2 Scope

This framework applies to:

1. Every onboarded software project.
2. Every Engineering Package (EP).
3. Every feature and material code change.
4. Every software release.
5. Every AI-generated or AI-modified production code contribution.

Project-specific requirements may impose stricter controls but must not weaken mandatory factory controls without an explicitly approved governance exception.

### 1.3 Governance Hierarchy

The governance hierarchy is:

1. Factory Governance – LAB-02.
2. Project-specific governance extensions.
3. Approved Engineering Specifications.
4. Task-level implementation instructions.
5. Code and technical implementation.

Lower-level instructions must not override higher-level policies.

---

## 2. GOVERNANCE PRINCIPLES

### GOV-P01 – Separation of Duties

The agent responsible for implementing code must not be the final independent authority responsible for accepting that code.

### GOV-P02 – Automated Quality Gates

Mandatory, machine-verifiable conditions must be enforced by CI/CD and repository controls.

AI statements alone are not sufficient evidence of compliance.

### GOV-P03 – Traceability

Every delivered change must be traceable through:

Requirement → Approved Specification → Task → Branch → Commit → Test → QA → Evidence → Release.

### GOV-P04 – Human Accountability

AI agents may analyze, recommend, implement, and verify within their assigned permissions.

Human authority retains final responsibility for specification approval, critical architecture decisions, merge authorization, production acceptance, and release decisions.

### GOV-P05 – Evidence-Based Acceptance

Every quality decision must be supported by reproducible evidence.

### GOV-P06 – Continuous Feedback

Production incidents, customer-found defects, model performance, and operational observations must feed back into engineering improvements.

### GOV-P07 – Least Privilege

Every agent and automation component receives only the permissions required for its assigned responsibilities.

### GOV-P08 – Fail Closed

If a mandatory quality condition is missing, invalid, stale, or unverifiable, the relevant gate must fail.

---

## 3. AUTHORITY AND RESPONSIBILITY

### 3.1 Human Authority

The Human Owner / Product Owner has authority over:

- Project acceptance and prioritization.
- Specification approval.
- Architecture baseline approval.
- Scope changes.
- Critical security and risk decisions.
- Merge approval.
- Staging acceptance.
- Canary expansion.
- Production release.
- Governance exceptions.

AI agents must never assume these authorities by default.

### 3.2 Engineering Roles

| Role | Responsibilities | Prohibited Activities |
|---|---|---|
| Engineering Orchestrator | Coordinates tasks, workflow, and agents | Overriding mandatory gates |
| Spec Analyst | Requirements, specifications, acceptance criteria | Coding before approval |
| Solution Architect | Architecture and technical design | Approving own implementation without review |
| Developer | Implementation and Self-Test | Final independent QA or self-merge |
| Test Engineer | Unit, integration, negative tests | Modifying production code merely to pass tests |
| Independent QA | Black-box and exploratory acceptance testing | Modifying source code |
| Security Reviewer | Security and dependency assessment | Waiving security policy without authority |
| Release Manager | Evidence, staging, deployment, rollback | Releasing without authorization |
| Documentation Engineer | Engineering documentation and traceability | Changing approved requirements without authorization |

### 3.3 Separation of Agent Context and Permissions

Independent QA must have:

- A separate working context from Developer.
- Read-only access to the tested source revision.
- No permission to modify source code.
- Access to approved test scenarios and expected results.
- Ability to operate the application and inspect logs and evidence.

Using a different agent name alone does not establish independence.

For high-risk financial or security-sensitive functionality, independent human review and independent validation datasets are additionally required.

### 3.4 Human Approval Authority

The Human Owner must explicitly approve:

- Baseline specifications.
- Material architecture changes.
- Governance exceptions.
- Final merge authorization where designated.
- Production release and canary expansion.

Approval must be recorded in an auditable system.

---

## 4. TEN MANDATORY QUALITY GATES

All Engineering Packages must pass the following gates in sequence.

### GATE 01 – SPECIFICATION

**Owner:** Spec Analyst  
**Approver:** Product Owner

Required outputs:

- Problem statement.
- Proposed solution.
- Input and output definitions.
- Business rules.
- Error handling.
- Acceptance Criteria.
- UI mockup or wireframe where applicable.
- Out-of-scope definition.
- Test scenarios.

Acceptance condition:

The Product Owner has approved the specification, and acceptance criteria are testable.

No production implementation may begin before approval.

### GATE 02 – CODE

**Owner:** Developer

Requirements:

- One task per development branch.
- Implementation must follow the approved specification.
- Changes must remain within the approved scope.
- Unused code and unnecessary dependencies must be removed.
- Pull Requests should normally remain at or below approximately 400 changed lines.

The 400-line threshold is a reviewability guideline, not an absolute technical limit.

Larger changes require justification and, where practical, decomposition into smaller tasks.

Acceptance condition:

A Pull Request exists and its scope is consistent with the approved specification.

### GATE 03 – DEVELOPER SELF-TEST

**Owner:** Developer

Every Pull Request must contain a Self-Test Report with four mandatory sections:

1. SIZE – Changed lines, files, and threshold assessment.
2. CLEANUP – Removed unused code, imports, functions, and dependencies.
3. HAPPY PATH – Realistic input, execution, and observed output.
4. EDGE CASES – Negative, empty, oversized, interrupted, repeated, and other relevant failure scenarios.

Actual test commands and execution results must be recorded.

A narrative claim without execution evidence is insufficient.

Acceptance condition:

All four sections are present and the reported tests have been executed.

### GATE 04 – CONTINUOUS INTEGRATION

**Owner:** GitHub Actions

Mandatory checks must include applicable:

- Self-Test Report validation.
- Syntax and build validation.
- Linting.
- Type checking.
- Unit tests.
- Integration tests.
- Security and dependency scanning.

For Python projects, the factory baseline may use Ruff, Mypy, and Pytest.

For other technology stacks, equivalent project-specific tools must be configured.

Any code change invalidates previous CI results for the changed revision.

Acceptance condition:

All required checks pass on the latest commit.

Missing Self-Test sections must stop the pipeline before downstream quality checks.

### GATE 05 – INDEPENDENT QA

**Owner:** Independent QA

QA must:

- Use a separate context from Developer.
- Inspect the exact candidate revision.
- Operate the actual application where feasible.
- Test desktop and mobile interfaces where relevant.
- Repeat realistic and negative scenarios.
- Create additional exploratory scenarios.
- Record reproducible failures.

The QA verdict must be exactly one of:

- PASS / ĐẠT
- FAIL / TRƯỢT

A FAIL report must identify:

- The issue.
- Expected behavior.
- Actual behavior.
- Reproduction steps.
- Tested commit SHA.

Improvement suggestions may be recorded separately and must not replace the PASS/FAIL verdict.

QA must never modify production source code.

If QA fails, Developer must correct the issue and restart the required validation sequence.

### GATE 06 – EVIDENCE

**Owner:** Independent QA  
**Reviewer:** Release Manager

Every QA result must have a corresponding evidence package containing:

- Feature and Engineering Package ID.
- Full commit SHA.
- CI execution reference.
- QA verdict.
- Test cases and outcomes.
- Reproduction steps.
- Screenshots and relevant logs.
- Browser and environment information.
- Desktop and mobile viewport dimensions where applicable.
- Test data identification.
- Known limitations and untested scenarios.

Evidence must be linked to the exact tested revision.

Any source revision change after QA invalidates the prior QA acceptance unless an explicitly defined and verified process establishes that the change cannot affect the accepted behavior. The default rule is to rerun QA.

Sensitive customer data must not be included in unprotected evidence artifacts.

### GATE 07 – MERGE

**Owners:** GitHub controls and Product Owner

Three mandatory conditions must be satisfied:

1. CI is green on the latest candidate revision.
2. Independent QA has passed the exact revision being merged.
3. Product Owner approval has been recorded.

Additional controls:

- Pull Request required.
- Direct pushes to protected main branch prohibited.
- Mandatory status checks enabled.
- Stale approvals dismissed after new commits.
- CODEOWNERS review configured where applicable.
- Required approvals enforced by repository settings.

Missing any mandatory condition blocks merging.

### GATE 08 – STAGING

**Owners:** Release Manager and Product Owner

Requirements:

- Deploy the candidate to a production-like staging environment.
- Keep the new feature disabled by default through Feature Flags where applicable.
- Use authorized test accounts.
- Execute all critical business workflows.
- Verify database, APIs, configuration, permissions, and integrations.
- Record staging results.

Acceptance condition:

Critical business workflows pass on the actual staging deployment.

Product Owner acceptance is required before proceeding to production exposure.

### GATE 09 – CONTROLLED RELEASE / CANARY

**Owner:** Product Owner  
**Execution:** Release Manager

Production exposure must be progressive and controlled.

A project-specific release plan must define:

- Initial exposure group.
- Expansion stages.
- Quantitative success thresholds.
- Monitoring period.
- Rollback triggers.
- Rollback owner.

Illustrative exposure levels may include 5%, 20%, 50%, and 100%.

These percentages are examples, not mandatory universal thresholds.

For financial risk models and fraud detection systems, Shadow Mode must be considered before decisions affect actual transactions or customers.

Automation of high-impact decisions requires separate business and risk approval.

### GATE 10 – MONITORING AND CONTINUOUS IMPROVEMENT

**Owner:** Operations and Monitoring Systems  
**Accountability:** Product Owner

Continuous monitoring must cover applicable:

- Availability.
- API latency.
- CPU and memory.
- Application errors.
- Security events.
- Customer-reported defects.
- Model performance.
- Data and model drift.

Alerts must reach the designated responsible person through an approved notification channel.

Incidents must be recorded, investigated, and linked to relevant releases.

Monitoring must remain active throughout the operational life of the product.

---

## 5. TWO-LAYER QUALITY GOVERNANCE FOR AI PRODUCTS

AI-enabled products must distinguish Software Quality from Model and Business Quality.

### 5.1 Software Quality

Evaluates whether the application:

- Implements the approved specification.
- Processes valid inputs correctly.
- Handles invalid inputs safely.
- Meets reliability and performance requirements.
- Protects data and system access.
- Operates correctly in deployment environments.

### 5.2 Model and Business Quality

Evaluates whether the AI model or agent produces acceptable business outcomes.

Applicable measures may include:

- Precision.
- Recall.
- False Positive Rate.
- False Negative Rate.
- Detection Latency.
- Model Drift.
- Data Quality.
- Decision Consistency.

Each project must define its own thresholds based on business risk and approved validation methodology.

Precision and Recall must not be presented as real-time ground-truth measures when fraud labels are delayed or unavailable.

### 5.3 Independent Model Validation

For high-impact AI functionality:

- Use independently governed validation datasets.
- Separate training and validation data.
- Record model and dataset versions.
- Preserve evaluation results.
- Review material model changes.
- Document known limitations and failure modes.

Software QA PASS does not automatically establish Model Quality PASS.

Both acceptance dimensions must be satisfied where both apply.

---

## 6. CHANGE MANAGEMENT

All material changes to approved specifications, architecture, data contracts, business rules, security controls, or model behavior must be recorded.

A change request must identify:

- Change ID.
- Reason for change.
- Affected requirements.
- Impact assessment.
- Security and risk implications.
- Required tests.
- Approval authority.

Changes affecting approved acceptance criteria require Product Owner approval.

Emergency changes must be recorded and reviewed retrospectively under an explicitly defined emergency process.

No AI agent may silently modify an approved specification.

---

## 7. SECURITY AND ACCESS GOVERNANCE

The factory must enforce:

1. Least-privilege access.
2. Protected main branches.
3. Secure secret management.
4. No production credentials in source code.
5. Dependency vulnerability scanning.
6. Appropriate static security analysis.
7. Controlled deployment permissions.
8. Auditability of privileged actions.
9. Data privacy and test-data protection.
10. Restricted access to production environments.

Developer, QA, CI, and Release permissions must be separated according to responsibility.

AI agents must not independently access or export sensitive production data unless specifically authorized under a documented and controlled procedure.

---

## 8. EXCEPTIONS AND POLICY WAIVERS

Mandatory controls cannot be bypassed through informal AI instructions.

Any exception must include:

- Exception ID.
- Policy being waived.
- Business justification.
- Risk assessment.
- Compensating controls.
- Expiration date.
- Human approver.

Exceptions must be documented and auditable.

No exception may authorize an AI agent to approve its own production release.

Security-critical and legally required controls cannot be waived unless the appropriate accountable authority explicitly authorizes a legally and operationally valid alternative.

---

## 9. ENFORCEMENT MODEL

Governance must be implemented through three complementary enforcement layers.

### Layer A – AI Agent Instructions

Implemented through:

- CLAUDE.md.
- Agent definitions.
- Skills.
- Task templates.
- Workflow instructions.

Purpose: Ensure agents follow their assigned roles and produce mandatory deliverables.

### Layer B – Automated Technical Enforcement

Implemented through:

- GitHub Actions.
- Branch protection or repository rulesets.
- Required status checks.
- Pull Request templates.
- CODEOWNERS.
- Test and security automation.
- Deployment permissions.

Purpose: Prevent unauthorized progression when machine-verifiable conditions are not satisfied.

### Layer C – Human Governance

Implemented through:

- Specification approval.
- Architecture approval.
- Pull Request approval.
- Staging acceptance.
- Production release approval.
- Exception authorization.

Purpose: Retain human accountability for critical decisions.

No single layer is sufficient on its own.

---

## 10. GOVERNANCE METRICS

The factory must progressively collect:

| Metric | Purpose |
|---|---|
| Customer-found defects | Defects detected by customers before the team |
| Defect severity | Measure impact |
| MTTD | Mean Time To Detect |
| MTTR | Mean Time To Recover |
| Recurring incidents | Identify unresolved systemic problems |
| CI failure rate | Measure engineering validation outcomes |
| QA failure rate | Identify implementation and specification gaps |
| Change failure rate | Measure release reliability |
| Rollback frequency | Assess deployment stability |

The primary customer-oriented quality indicator is the number and severity of defects found by customers before the engineering team detects them.

Metrics must be interpreted in context; a low reported defect count is not evidence of quality if monitoring or customer feedback is inadequate.

---

## 11. GOVERNANCE DOCUMENT CONTROL

This document is a factory-level governance baseline.

Changes require:

1. A documented change proposal.
2. Impact assessment.
3. Human review.
4. Approval by the Factory Owner.
5. Version increment.
6. Git commit and traceability.

Projects may adopt stricter controls through project-specific governance extensions.

---

## 12. ACCEPTANCE CRITERIA

LAB-02 may be approved when:

- The governance principles are documented.
- Authority and responsibilities are clearly defined.
- All ten Quality Gates are specified.
- Agent separation and permissions are established.
- CI, QA, Evidence, and Merge requirements are defined.
- Staging, Canary, Monitoring, and Rollback responsibilities are defined.
- AI-specific quality requirements are included.
- Exception management is documented.
- Technical and human enforcement responsibilities are distinguished.

---

**END OF DOCUMENT**

ClaudeCoding_LAB – Engineering Software with Discipline, Evidence, and Human Oversight.