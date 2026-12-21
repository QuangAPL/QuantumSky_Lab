# LAB-04 – ENGINEERING WORKFLOW

**Document Type:** Engineering Process & Lifecycle Specification  
**Document ID:** LAB-04  
**Version:** 1.1  
**Status:** Baseline Specification  
**Owner:** QuangAPL  
**Date:** 19 December 2026  
**Language:** English

## 04.1 – PURPOSE, SCOPE & WORKFLOW PRINCIPLES

### 1. Purpose

This document defines the Standard Engineering Lifecycle for QuantumSky_Lab.

Its purpose is to establish a consistent, controlled, and traceable workflow through which engineering requests are received, analyzed, designed, implemented, verified, reviewed, approved, released, and maintained.

LAB-04 defines:

- The standard engineering lifecycle.

- Workflow stages and their objectives.

- Entry and exit conditions for each stage.

- Task progression and state transitions.

- Deliverable and evidence requirements.

- Cross-role coordination and handoffs.

- Change, defect, and emergency workflows.

- Exception handling and workflow recovery.

- Completion and closure conditions.

The workflow must ensure that engineering activities are performed systematically and that no material activity bypasses its required review, verification, approval, or authorization conditions.

### 2. Scope

This specification applies to engineering activities performed within QuantumSky_Lab, including:

- New project development.

- Feature implementation.

- Enhancement and change requests.

- Defect correction.

- Refactoring and technical improvements.

- Security-related remediation.

- Maintenance and operational updates.

- Release preparation and deployment.

The workflow applies regardless of whether work is performed by a single agent instance, multiple specialist agents, or a combination of AI agents and human contributors.

### 3. Relationship with Other LAB Documents

LAB-04 operates within the architecture and governance established by the other LAB specifications.

| **Document**                        | **Relationship to LAB-04**                                              |
|-------------------------------------|-------------------------------------------------------------------------|
| LAB-01 – Factory Architecture       | Provides the architectural foundation and operating model               |
| LAB-02 – Engineering Governance     | Defines governance policies and mandatory organizational constraints    |
| LAB-03 – Agent Organization         | Defines roles, responsibilities, authority, and coordination boundaries |
| LAB-04 – Engineering Workflow       | Defines the standard engineering lifecycle                              |
| LAB-05 – Quality Gate Specification | Defines detailed mandatory quality controls and gate criteria           |
| LAB-06 – Claude Code Configuration  | Implements applicable workflow rules through Claude Code configuration  |
| LAB-07 – GitHub and CI/CD           | Implements automated workflow enforcement and engineering controls      |
| LAB-08 – Factory Validation         | Verifies that the factory can operate according to its specifications   |
| LAB-09 – Project Onboarding         | Defines the reusable process for initializing new projects              |

LAB-04 defines workflow behavior and lifecycle requirements.

It does not replace the detailed technical specifications owned by LAB-05, LAB-06, or LAB-07.

### 4. Workflow Principles

#### 4.1 Explicit Workflow

Every material engineering activity must follow an identifiable workflow with defined stages and completion conditions.

#### 4.2 Controlled Progression

Work must progress only when the applicable entry and exit conditions have been satisfied.

#### 4.3 Evidence-Based Completion

A task must not be considered complete solely because an agent reports that its work has finished.

Completion must be supported by the required deliverables and evidence.

#### 4.4 Separation of Execution and Verification

Implementation, testing, independent quality assessment, security review, and approval remain distinct activities.

#### 4.5 Human Authority

Decisions reserved for the Human Owner must be submitted for explicit human authorization.

#### 4.6 Traceability

Material workflow activities must be traceable to their originating request, assigned task, responsible role, deliverables, verification evidence, and approval records.

#### 4.7 Risk-Based Control

The level of review, verification, and approval must be appropriate to the risk and impact of the engineering activity.

Risk-based tailoring must not eliminate mandatory governance or quality controls.

#### 4.8 Controlled Exceptions

Exceptions must be explicitly authorized, documented, and restricted to conditions permitted by the applicable governance policies.

#### 4.9 Continuous Improvement

Workflow performance, recurring defects, bottlenecks, and operational findings must contribute to continuous process improvement.

### 5. Workflow Boundary

The Standard Engineering Lifecycle begins when an engineering request is formally submitted for processing.

It ends when the requested engineering outcome has been accepted, all applicable release or delivery activities have been completed, and the required records have been finalized.

Project onboarding and factory-level validation are governed by LAB-09 and LAB-08 respectively, although their activities may initiate or interact with the engineering lifecycle.

## 04.2 – STANDARD ENGINEERING LIFECYCLE OVERVIEW

### 1. Lifecycle Model

QuantumSky_Lab adopts a staged engineering lifecycle with controlled progression and feedback loops.

The standard lifecycle consists of ten primary stages (S0–S9), with S6B added and S8 split into S8A and S8B:

| **Stage** | **Name**                              | **Primary Objective**                                |
|-----------|---------------------------------------|------------------------------------------------------|
| S0        | Request Intake & Registration         | Capture and register engineering requests            |
| S1        | Discovery & Requirements Analysis     | Understand the problem and define requirements       |
| S2        | Solution Design & Architecture        | Establish an approved technical solution             |
| S3        | Planning & Task Decomposition         | Prepare executable tasks and dependencies            |
| S4        | Implementation                        | Produce the required engineering changes             |
| S5        | Testing & Verification                | Verify implementation behavior                       |
| S6        | Independent Quality & Security Review | Assess quality and security independently            |
| S6B       | Integration & Merge                   | Integrate the verified revision into the protected branch under authorization |
| S7        | Release Readiness & Authorization     | Establish release readiness and obtain authorization |
| S8        | Deployment & Delivery (stage group)   | Deliver the approved engineering outcome; consists of S8A and S8B |
| S8A       | Staging & Acceptance                  | Validate the candidate on production-like staging and obtain acceptance |
| S8B       | Controlled Release / Canary           | Expose the release progressively to production under authorization |
| S9        | Post-Release Review & Closure         | Evaluate the outcome and close the workflow          |

The lifecycle is the standard path, not an assertion that every minor task requires ten separate approval events.

The applicable stages and controls depend on the work type, risk, and scope.

However, required stages and mandatory controls cannot be skipped merely for convenience.

**Alignment with the LAB-01 approved lifecycle.** LAB-04 refines, and does not replace, the twelve-step lifecycle approved in LAB-01 Section 7:

| LAB-01 step | LAB-04 stage |
|---|---|
| 1. Project Intake | S0 |
| 2. Specification | S1 |
| 3. Architecture and Design | S2 (and S3 planning) |
| 4. Development | S4 |
| 5. Developer Self-Test | S4 (Self-Test Report is an S4 exit condition) |
| 6. Continuous Integration | S5 (CI runs on every pushed revision) |
| 7. Independent QA | S6 |
| 8. Evidence and Review | S6 (evidence package at the tested SHA) |
| 9. Merge Approval | S6B |
| 10. Staging and Acceptance | S7, S8A |
| 11. Controlled Release | S8B |
| 12. Monitoring and Continuous Improvement | S9 and ongoing QG-10 monitoring |

### 2. Lifecycle Flow

```text
S0   REQUEST INTAKE & REGISTRATION
 |
S1   DISCOVERY & REQUIREMENTS ............ AP-1 / QG-01
 |
S2   SOLUTION DESIGN & ARCHITECTURE ...... AP-2 / QG-02
 |
S3   PLANNING & TASK DECOMPOSITION
 |
S4   IMPLEMENTATION + DEVELOPER SELF-TEST  QG-03
 |
S5   TESTING & VERIFICATION (incl. CI) ... QG-04
 |
S6   INDEPENDENT QA & SECURITY REVIEW .... QG-05 / QG-05M / QG-06
 |
S6B  INTEGRATION & MERGE ................. AP-6 / QG-07
 |
S7   RELEASE READINESS & AUTHORIZATION ... QG-08 (readiness part)
 |
S8A  STAGING & ACCEPTANCE ................ AP-7 / QG-08 (staging part)
 |
S8B  CONTROLLED RELEASE / CANARY ......... AP-8 / QG-09
 |
S9   POST-RELEASE REVIEW & CLOSURE ....... QG-10
 |
WORK COMPLETED
```

Feedback loops:

- Requirements clarification may return work to S1.

- Architecture changes may return work to S2.

- Planning changes may return work to S3.

- Implementation defects may return work to S4.

- Failed testing may return work to S4 or S5.

- Failed QA or security review may return work to the relevant corrective stage.

- Failed release readiness may return work to the responsible preceding stage.

- Failed staging acceptance (S8A) returns work to S4 or S1 as appropriate; a failed canary step (S8B) triggers rollback and a defect or emergency workflow.

- Post-release incidents may initiate a new defect or emergency workflow.

### 3. Workflow Execution Model

The lifecycle operates at two related levels.

**Project-Level Workflow**

Controls the overall engineering initiative, including scope, requirements, architecture, major milestones, and final delivery.

**Task-Level Workflow**

Controls individual engineering tasks, such as implementation, testing, defect correction, documentation, and review.

A project may contain multiple tasks that progress independently, subject to their dependencies and applicable governance requirements.

Completion of an individual task does not automatically mean that the project is complete.

### 4. Workflow Coordination

The Engineering Orchestrator coordinates the lifecycle by:

- Registering and classifying work.

- Assigning responsibilities.

- Tracking stage progression.

- Managing dependencies.

- Coordinating specialist activities.

- Identifying blockers.

- Initiating required reviews.

- Coordinating handoffs.

- Escalating decisions beyond delegated authority.

The Engineering Orchestrator does not independently determine that a specialist deliverable has passed a review assigned to another role.

## 04.3 – WORKFLOW STAGES & EXIT CRITERIA

### 1. S0 – REQUEST INTAKE & REGISTRATION

**Objective**

Capture engineering requests and establish a traceable starting point for the workflow.

**Activities**

- Receive the request.

- Identify the requesting authority or source.

- Record the business or technical objective.

- Identify the affected project or system.

- Determine the initial scope and expected outcome.

- Identify known constraints and dependencies.

- Classify the request.

- Assign an initial priority and risk level.

- Identify missing information.

**Primary Responsibility**

Engineering Orchestrator coordinates intake.

Spec Analyst may assist with initial clarification.

**Expected Deliverables**

- Registered engineering request.

- Request identifier.

- Initial scope description.

- Initial classification.

- Initial risk assessment.

- Clarification requests, where necessary.

**Exit Criteria**

S0 may be completed when:

1.  The request has been registered.

2.  Its objective is sufficiently understood for further analysis.

3.  Its project context is identified.

4.  Required clarification has been obtained or explicitly recorded as outstanding.

5.  The request has been routed to the appropriate next activity.

Requests outside the authorized project scope must be rejected, deferred, or escalated as appropriate.

### 2. S1 – DISCOVERY & REQUIREMENTS ANALYSIS

**Objective**

Establish a clear and sufficiently complete understanding of the requested engineering outcome.

**Activities**

- Analyze business and user needs.

- Identify functional requirements.

- Identify non-functional requirements.

- Identify constraints and assumptions.

- Identify dependencies.

- Clarify ambiguous or conflicting requirements.

- Define acceptance criteria.

- Assess requirement risks.

- Identify requirements requiring human decisions.

**Primary Responsibility**

Spec Analyst.

Supporting Roles:

- Solution Architect.

- Developer.

- Test Engineer.

- Independent QA.

- Security Reviewer.

- Human Owner where approval or clarification is required.

**Expected Deliverables**

- Requirements specification.

- Functional and non-functional requirements.

- Acceptance criteria.

- Requirement traceability records.

- Assumption and dependency records.

- Open issue list.

**Exit Criteria**

S1 may be completed when:

1.  Requirements are sufficiently clear for solution design.

2.  Acceptance criteria are defined.

3.  Important assumptions and constraints are documented.

4.  Requirement conflicts have been resolved or escalated.

5.  Required human decisions have been obtained.

6.  Applicable specification approval has been recorded.

Unapproved material scope or requirement changes must not silently enter implementation.

The specification reaches `main` through a lifecycle document pull request (ADR-0004): the Spec Analyst commits it on `ep-NNNN/spec-<slug>` and opens `[<EP-ID>] spec: <summary>` as the development identity, after AP-0. The approval (AP-1) is recorded by the Human Owner setting `status: approved` in the document and approving the pull request by review at its head commit.

### 3. S2 – SOLUTION DESIGN & ARCHITECTURE

**Objective**

Define a technically coherent solution that satisfies the approved requirements and organizational constraints.

**Activities**

- Analyze technical feasibility.

- Define system components and boundaries.

- Design interfaces and integrations.

- Identify data structures and data flows.

- Evaluate technical alternatives.

- Identify security considerations.

- Identify performance and scalability considerations.

- Assess architectural risks.

- Document significant architectural decisions.

**Primary Responsibility**

Solution Architect.

Supporting Roles:

- Spec Analyst.

- Developer.

- Test Engineer.

- Security Reviewer.

- Independent QA.

- Human Owner for designated critical decisions.

**Expected Deliverables**

- Solution architecture.

- Technical design.

- Interface specifications.

- Architecture Decision Records.

- Technical risk assessment.

- Security and integration considerations.

**Exit Criteria**

S2 may be completed when:

1.  The proposed solution addresses approved requirements.

2.  Major components and interfaces are defined.

3.  Relevant technical risks are documented.

4.  Security and operational considerations are addressed.

5.  Design dependencies are identified.

6.  Required architecture review and approval have been completed.

The architecture reaches `main` through a lifecycle document pull request (ADR-0004): the Solution Architect commits it on `ep-NNNN/arch-<slug>` and opens `[<EP-ID>] arch: <summary>` once the specification is approved on the base branch. AP-2 is recorded as for AP-1.

Critical architectural decisions reserved for the Human Owner must receive explicit authorization.

### 4. S3 – PLANNING & TASK DECOMPOSITION

**Objective**

Translate the approved solution into executable and traceable engineering work.

**Activities**

- Decompose the solution into tasks.

- Identify task dependencies.

- Assign responsible roles.

- Define expected deliverables.

- Define task-level acceptance conditions.

- Identify required reviewers.

- Identify required Quality Gates and Approval Points.

- Determine task priorities.

- Establish execution sequence.

- Identify parallel work opportunities.

**Primary Responsibility**

Engineering Orchestrator.

Supporting Roles:

- Spec Analyst.

- Solution Architect.

- Developer.

- Test Engineer.

- Independent QA.

- Security Reviewer.

- Release Manager.

**Expected Deliverables**

- Engineering work plan.

- Task breakdown structure.

- Task assignments.

- Dependency map.

- Execution sequence.

- Verification plan.

- Release considerations.

**Exit Criteria**

S3 may be completed when:

1.  Required work has been decomposed into manageable tasks.

2.  Each material task has an identifiable owner.

3.  Dependencies are understood.

4.  Expected outputs and acceptance conditions are defined.

5.  Required reviews, Quality Gates, and Approval Points are identified.

6.  Tasks are ready for execution.

Tasks with unresolved mandatory requirements or missing authorization must not be marked ready.

### 5. S4 – IMPLEMENTATION

**Objective**

Execute approved engineering tasks and produce the required implementation deliverables.

**Activities**

- Review task instructions and approved design.

- Inspect relevant project context.

- Implement authorized changes.

- Follow coding and architectural standards.

- Perform implementation-level checks.

- Update relevant technical documentation.

- Record implementation decisions and deviations.

- Correct implementation defects.

- Submit changes for testing and review.

**Primary Responsibility**

Developer.

Supporting Roles:

- Engineering Orchestrator.

- Solution Architect.

- Spec Analyst.

- Documentation Engineer.

- Security Reviewer where security-sensitive implementation is involved.

**Expected Deliverables**

- Source code changes.

- Configuration changes where authorized.

- Implementation notes.

- Unit tests or implementation-level tests.

- Self-Test Report with the four mandatory sections (SIZE, CLEANUP, HAPPY PATH, EDGE CASES) and the executed commands and results (LAB-02 Gate 03; format in LAB-06 Section 06.13).

- Updated technical documentation.

- Pull request on a branch that follows the factory naming scheme, scoped to one task.

- Implementation completion report.

**Exit Criteria**

S4 may be completed when:

1.  The assigned implementation scope is complete.

2.  Changes are traceable to approved requirements or tasks.

3.  Implementation-level checks have been performed as required.

4.  Known deviations are documented.

5.  Required implementation evidence is available.

6.  The deliverable has been submitted for testing and review.

S4 completion does not imply that the implementation has passed testing, independent QA, security review, or approval.

### 6. S5 – TESTING & VERIFICATION

**Objective**

Verify that the implementation behaves as expected and satisfies applicable technical and functional requirements.

**Activities**

- Review approved acceptance criteria.

- Prepare or update test cases.

- Execute relevant tests.

- Perform regression testing where applicable.

- Validate functional behavior.

- Validate non-functional requirements where applicable.

- Record test results.

- Identify and classify defects.

- Verify defect corrections.

- Maintain test evidence.

**Primary Responsibility**

Test Engineer.

Supporting Roles:

- Developer.

- Spec Analyst.

- Solution Architect.

- Independent QA.

**Expected Deliverables**

- Test plan or test scope.

- Test cases.

- Test execution results.

- Green CI results on the latest head commit (any new commit invalidates earlier CI results).

- Defect reports.

- Regression test evidence.

- Verification summary.

**Exit Criteria**

S5 may be completed when:

1.  Applicable test activities have been executed.

2.  Test results are recorded.

3.  Required evidence is available.

4.  Blocking defects have been resolved or formally handled according to governance.

5.  Required regression verification has been completed.

6.  The verification outcome is explicitly recorded.

Possible outcomes:

- PASS.

- PASS WITH OBSERVATIONS.

- FAIL.

- INCONCLUSIVE.

FAIL and INCONCLUSIVE outcomes must not be treated as successful verification.

### 7. S6 – INDEPENDENT QUALITY & SECURITY REVIEW

**Objective**

Obtain the required independent quality assessment and security review before the work proceeds to release readiness.

**Activities**

**Independent QA**

- Evaluate deliverables against approved requirements.

- Review test evidence.

- Assess acceptance criteria.

- Identify missing or inconsistent evidence.

- Record quality findings.

- Issue an independent assessment.

**Security Reviewer**

- Review security-relevant design and implementation.

- Assess identified security risks.

- Review access-control and data-protection considerations.

- Evaluate security findings.

- Record remediation requirements or clearance recommendations.

**Primary Responsibilities**

- Independent QA.

- Security Reviewer.

Supporting Roles:

- Developer.

- Test Engineer.

- Solution Architect.

- Release Manager.

- Engineering Orchestrator.

**Expected Deliverables**

- Independent QA report for the exact candidate commit SHA.

- Evidence package at `evidence/<EP-ID>/<SHA>/` on the protected evidence branch (LAB-02 Gate 06).

- Model validation report (QG-05M) where the change affects AI model behavior.

- QA assessment outcome.

- Security review report where required.

- Security findings and remediation records.

- Outstanding risk register.

- Review completion evidence.

**Exit Criteria**

S6 may be completed when:

1.  Required independent QA activities have been completed.

2.  Required security review activities have been completed.

3.  Findings have been recorded.

4.  Mandatory blockers have been resolved or handled through an explicitly authorized process.

5.  Required reassessment has been completed.

6.  Review outcomes are available for release readiness evaluation.

The Engineering Orchestrator cannot override a failed independent QA assessment or unresolved mandatory security blocker.

### 7B. S6B – INTEGRATION & MERGE

**Objective**

Integrate the independently verified revision into the protected target branch under recorded authorization.

**Activities**

- Confirm that CI is green on the head commit.

- Confirm that the Independent QA decision is OPEN for that exact commit SHA.

- Confirm security clearance where applicable.

- Confirm that no new commit has been added since QA (otherwise return to S5/S6).

- Request merge approval from the Human Owner.

- Merge through the protected mechanism.

**Primary Responsibility**

Human Owner (approval) and technical enforcement (branch protection). The Engineering Orchestrator coordinates.

**Expected Deliverables**

- Merge approval record (by an account other than the pull-request author).

- Merged commit reference.

**Exit Criteria**

S6B may be completed when QG-07 is OPEN, AP-6 is recorded, and the merge has been executed through the protected mechanism.

### 8. S7 – RELEASE READINESS & AUTHORIZATION

**Objective**

Determine whether the engineering deliverable is ready for release and obtain all required authorization.

**Activities**

- Verify implementation completion.

- Confirm required testing results.

- Confirm independent QA outcome.

- Confirm security review status.

- Verify required documentation.

- Review unresolved risks.

- Confirm deployment dependencies.

- Review rollback or recovery arrangements where applicable.

- Check required approval records.

- Submit authorization requests.

**Primary Responsibility**

Release Manager.

Supporting Roles:

- Engineering Orchestrator.

- Independent QA.

- Security Reviewer.

- Test Engineer.

- Developer.

- Human Owner.

**Expected Deliverables**

- Release readiness checklist.

- Release plan.

- Release notes or release summary.

- Outstanding risk assessment.

- Rollback or recovery plan where applicable.

- Approval records.

- Release authorization status.

**Exit Criteria**

S7 may be completed when:

1.  All applicable release prerequisites are satisfied.

2.  Required quality and security outcomes are available.

3.  Mandatory blockers have been resolved.

4.  Required approvals have been obtained.

5.  Authorization to deploy the release candidate to staging has been recorded, and the production release authorization request (AP-8) has been prepared.

6.  Deployment conditions are established.

Release readiness and release authorization are distinct.

The Release Manager may assess readiness but cannot assume Human Owner approval authority where human authorization is required.

### 9. S8 – DEPLOYMENT & DELIVERY

S8 is a stage group consisting of S8A (Staging & Acceptance) and S8B (Controlled Release / Canary). Both sub-stages are mandatory for production releases. For deliverables that are not deployed to production (for example, factory documentation), S8 is satisfied by the applicable delivery record.

#### 9A. S8A – STAGING & ACCEPTANCE

**Objective**

Validate the release candidate on a production-like staging environment and obtain acceptance for production exposure.

**Activities**

- Deploy the identified release candidate to staging.

- Keep new features disabled by default through feature flags where applicable.

- Use authorized test accounts and protected test data.

- Execute all critical business workflows.

- Verify database, APIs, configuration, permissions, and integrations.

- Record staging results.

**Primary Responsibility**

Release Manager. Acceptance by the Human Owner / Product Owner (AP-7).

**Expected Deliverables**

- Staging deployment record and artifact identifier.

- Staging test results for critical workflows.

- Staging acceptance record.

**Exit Criteria**

S8A may be completed when critical business workflows pass on the staging deployment, the results are recorded, and AP-7 is recorded.

#### 9B. S8B – CONTROLLED RELEASE / CANARY

**Objective**

Expose the release to production progressively and under explicit authorization.

**Activities**

- Confirm production release authorization (AP-8).

- Execute the project release plan: initial exposure group, expansion stages, quantitative success thresholds, monitoring period, rollback triggers, and rollback owner.

- For financial risk and fraud-detection functionality, operate in Shadow Mode before decisions affect real transactions or customers, unless the Human Owner has recorded a justified alternative.

- Obtain authorization for each exposure expansion step.

- Monitor deployment results and initiate rollback when a trigger is met.

- Record deployment evidence and notify relevant stakeholders.

**Primary Responsibility**

Release Manager (execution). Human Owner / Product Owner (authorization).

Supporting Roles:

- Developer.

- Test Engineer.

- Security Reviewer.

- Engineering Orchestrator.

**Expected Deliverables**

- Deployment record and deployed artifact identifier.

- Exposure-stage records with threshold results.

- Post-deployment verification evidence.

- Incident or rollback records where applicable.

- Delivery notification.

**Exit Criteria**

S8B may be completed when:

1.  The authorized exposure plan has been executed to its final approved stage, or the release has been rolled back and recorded.

2.  The delivered version is identifiable.

3.  Required post-deployment checks have been completed.

4.  Deployment results have been recorded.

5.  Any deployment failure has been handled through the applicable recovery process.

6.  Delivery status has been communicated.

A deployment failure must not be recorded as successful delivery.

### 10. S9 – POST-RELEASE REVIEW & CLOSURE

**Objective**

Evaluate the completed engineering activity, finalize its records, and capture relevant operational knowledge.

**Activities**

- Review the delivered outcome.

- Confirm completion against the original request.

- Review post-release findings.

- Record unresolved non-blocking observations.

- Verify documentation completeness.

- Finalize traceability records.

- Record lessons learned where relevant.

- Close completed tasks and the parent workflow.

- Identify follow-up work.

**Primary Responsibility**

Engineering Orchestrator coordinates closure.

Supporting Roles:

- Documentation Engineer.

- Release Manager.

- Independent QA.

- Test Engineer.

- Human Owner where acceptance is reserved for humans.

**Expected Deliverables**

- Engineering completion report.

- Final task status.

- Updated documentation.

- Final decision and approval records.

- Lessons learned where applicable.

- Follow-up task list.

- Workflow closure record.

**Exit Criteria**

S9 may be completed when:

1.  The requested engineering outcome has been delivered or its final disposition documented.

2.  Required verification and approvals are recorded.

3.  Required documentation is complete.

4.  Material findings and outstanding risks are recorded.

5.  Relevant tasks are closed or explicitly retained as open follow-up work.

6.  The final workflow status is recorded.

Closure must not conceal unresolved mandatory requirements.

## 04.4 – WORKFLOW STATES & TRANSITION RULES

### 1. Purpose

This section defines the standard states used to represent engineering workflow progression.

Workflow states provide a consistent representation of task status across agents, projects, and engineering activities.

### 2. Standard Workflow States

| **State**        | **Meaning**                                                  |
|------------------|--------------------------------------------------------------|
| INTAKE           | Request has been received but not yet classified             |
| TRIAGED          | Request has been analyzed and classified                     |
| READY            | Required prerequisites for execution are satisfied           |
| IN_PROGRESS      | Assigned work is being executed                              |
| BLOCKED          | Work cannot proceed due to an unresolved dependency or issue |
| SUBMITTED        | Deliverable has been submitted for review                    |
| IN_REVIEW        | Required review or verification is in progress               |
| REWORK_REQUIRED  | Corrections are required before progression                  |
| VERIFIED         | Required verification activities have passed                 |
| PENDING_APPROVAL | Awaiting required approval or authorization                  |
| APPROVED         | Required approval has been recorded                          |
| MERGED           | The verified revision has been integrated into the protected branch |
| RELEASE_READY    | Release prerequisites are satisfied                          |
| DEPLOYING        | Authorized deployment is in progress                         |
| DELIVERED        | The intended delivery activity has succeeded                 |
| CLOSED           | All applicable closure conditions are satisfied              |
| CANCELLED        | Work has been formally cancelled                             |
| REJECTED         | Request or deliverable has been rejected                     |

ESCALATED may be recorded as a workflow flag or status, depending on implementation.

This state model is the single authoritative workflow state model for QuantumSky_Lab. LAB-03 refers to it, and LAB-07 implements it in GitHub (issue/project fields or labels). Defect statuses in Section 04.6 are a specialization for defect records and map to these states.

### 3. Standard Transition Model

```text
INTAKE -> TRIAGED -> READY -> IN_PROGRESS -> SUBMITTED -> IN_REVIEW
       -> VERIFIED -> PENDING_APPROVAL -> APPROVED -> MERGED
       -> RELEASE_READY -> DEPLOYING -> DELIVERED -> CLOSED
```

Alternative transitions:

- IN_PROGRESS → BLOCKED.

- BLOCKED → IN_PROGRESS.

- IN_REVIEW → REWORK_REQUIRED.

- REWORK_REQUIRED → IN_PROGRESS.

- REWORK_REQUIRED → SUBMITTED.

- PENDING_APPROVAL → REJECTED.

- PENDING_APPROVAL → IN_PROGRESS where further work is required.

- DEPLOYING → BLOCKED when deployment cannot proceed.

- DEPLOYING → REWORK_REQUIRED or recovery workflow when deployment fails.

### 4. Transition Rules

Every material state transition must have:

- A valid originating state.

- An authorized initiating role or system.

- Satisfied transition conditions.

- Required evidence.

- A recorded transition outcome.

A state transition must not be performed solely to make a dashboard or report appear complete.

### 5. Distinct Completion Concepts

The following concepts must remain distinct:

**Execution Complete**

The assigned work has been performed.

**Verification Complete**

Required verification has been performed and its outcome recorded.

**Approval Complete**

Required authority has formally approved the relevant action.

**Delivery Complete**

The approved outcome has been successfully delivered.

**Workflow Closed**

All applicable closure conditions have been satisfied.

These states are not interchangeable.

### 6. Blocked Work

A task must be marked BLOCKED when it cannot proceed because of:

- Missing requirements.

- Unavailable dependencies.

- Unresolved technical conflicts.

- Missing approval.

- Failed mandatory verification.

- Security concerns.

- Insufficient access or permissions.

- External operational constraints.

The blocker record must identify its cause, impact, responsible party, and required resolution.

### 7. Rework

Rework must return the task to an appropriate execution or analysis state.

The rework record must identify:

- Original finding.

- Required correction.

- Responsible role.

- Affected deliverable.

- Required reassessment.

- Expected completion conditions.

A corrected deliverable must undergo the applicable verification again.

## 04.5 – WORK TYPES & WORKFLOW VARIANTS

### 1. Purpose

Not all engineering requests require the same amount of analysis, design, implementation, and review.

This section defines standard work categories and permissible workflow tailoring.

Tailoring may reduce unnecessary process overhead but must not bypass mandatory controls.

### 2. Standard Work Categories

#### 2.1 New Feature

A new capability or significant extension of an existing system.

Typical workflow:

S0 → S1 → S2 → S3 → S4 → S5 → S6 → S6B → S7 → S8 → S9.

#### 2.2 Enhancement

An improvement to existing functionality without fundamentally changing the system's scope or architecture.

Typical workflow:

S0 → S1 → S2 where applicable → S3 → S4 → S5 → S6 where required → S6B → S7 → S8 → S9.

#### 2.3 Bug Fix

Correction of an identified defect.

Typical workflow:

S0 → S1 → S3 → S4 → S5 → S6 where required → S6B → S7 where release is involved → S8 → S9.

The analysis stage must establish the defect's cause, impact, and expected correction.

#### 2.4 Refactoring

Internal code or architecture improvement intended to preserve externally expected behavior unless an approved change explicitly states otherwise.

Typical workflow:

S0 → S1 → S2 where necessary → S3 → S4 → S5 → S6 where required → S6B → S7 → S8 → S9.

Regression verification is particularly important.

#### 2.5 Security Remediation

Correction of a security vulnerability or security-control deficiency.

Typical workflow:

S0 → S1 → S2 where necessary → S3 → S4 → S5 → S6 → S6B → S7 → S8 → S9.

Security review must be performed by the Security Reviewer according to the applicable requirements.

#### 2.6 Configuration or Documentation Change

A change that primarily affects configuration or documentation rather than application behavior.

Typical workflow:

S0 → S1 as required → S3 → S4 → S5 or equivalent validation → S6 where required → S6B → S7/S8 where applicable → S9.

The workflow may be simplified when risk and impact are demonstrably low.

Changes to factory configuration (`CLAUDE.md`, `.claude/**`, `.github/**`) are never low-risk by default: they require Human Owner review (LAB-06 Section 06.8).

#### 2.7 AI Model or Decision-Logic Change

A change to model behavior, features, thresholds, training or validation data, or automated decision logic.

Typical workflow:

S0 → S1 → S2 → S3 → S4 → S5 → S6 (including QG-05M) → S6B → S7 → S8A → S8B (Shadow Mode where required) → S9.

Software QA PASS does not establish model quality; QG-05M is mandatory (LAB-02 Section 5).

### 3. Workflow Classification

Each request should be classified according to:

- Work type.

- Scope.

- Business impact.

- Technical complexity.

- Security impact.

- Operational impact.

- Data sensitivity.

- Reversibility.

- Required approval level.

The classification determines which stages, reviews, and controls apply.

### 4. Workflow Tailoring

Workflow tailoring may include:

- Combining related analysis activities.

- Reducing unnecessary documentation for minor changes.

- Using automated verification where appropriate.

- Running independent activities in parallel.

- Reusing approved architecture and requirements.

- Applying an abbreviated path for low-risk maintenance.

Workflow tailoring must not:

1.  Bypass mandatory approval.

2.  Eliminate required independent verification.

3.  Suppress security review where required.

4.  Remove required technical controls.

5.  Conceal unresolved blockers.

6.  Convert unverified work into an approved deliverable.

### 5. Risk-Based Workflow Requirements

| **Risk Level** | **Workflow Expectations**                                                                  |
|----------------|--------------------------------------------------------------------------------------------|
| Low            | Simplified workflow may be permitted with applicable baseline checks                       |
| Medium         | Standard analysis, implementation, verification, and review                                |
| High           | Expanded review, explicit risk assessment, and designated approvals                        |
| Critical       | Immediate risk assessment, strict control enforcement, and human escalation where required |

Detailed risk classification rules and mandatory quality thresholds are specified in the applicable governance and quality documents.

## 04.6 – CHANGE, DEFECT & EMERGENCY WORKFLOWS

### 1. Purpose

This section defines how the engineering lifecycle handles changes to approved work, discovered defects, and urgent corrective activities.

These workflows must preserve traceability and governance even when work is performed under time pressure.

### 2. Change Request Workflow

A change request modifies an approved requirement, design, implementation scope, or expected outcome.

**Process**

1.  Register the change request.

2.  Identify the affected requirements and deliverables.

3.  Analyze the business and technical impact.

4.  Assess architecture, security, testing, and operational implications.

5.  Identify affected tasks and dependencies.

6.  Determine required approval authority.

7.  Obtain required approval.

8.  Update the relevant specifications and plans.

9.  Execute the approved change.

10. Verify and review the resulting changes.

11. Update traceability and close the change record.

**Change Control Rules**

- Material scope changes require the designated Human Owner approval.

- Approved requirements must not be silently modified.

- Architectural changes must receive the required architectural review.

- Changes affecting security or production operations must receive appropriate assessment.

- A change request must be traceable to the work it modifies.

### 3. Defect Management Workflow

A defect is a discrepancy between expected and actual behavior or a violation of an approved engineering requirement.

**Process**

1.  Register the defect.

2.  Record reproduction steps or supporting evidence.

3.  Assess severity and impact.

4.  Identify affected components and requirements.

5.  Assign the defect to the appropriate responsible role.

6.  Analyze the root cause where practical.

7.  Implement the correction.

8.  Perform relevant testing.

9.  Perform regression testing where applicable.

10. Obtain required independent review.

11. Record verification results.

12. Close the defect when acceptance conditions are satisfied.

**Defect Statuses**

- OPEN

- TRIAGED

- ASSIGNED

- IN_PROGRESS

- FIX_SUBMITTED

- IN_VERIFICATION

- REOPENED

- RESOLVED

- CLOSED

- DEFERRED

- REJECTED

A defect must not be closed solely because a code change has been submitted.

### 4. Emergency Workflow

An emergency workflow is used when immediate corrective action is necessary to address a critical operational, security, or service-impacting condition.

Examples include:

- Critical production incidents.

- Active security threats.

- Severe service disruption.

- Data integrity incidents.

- Critical failures requiring urgent remediation.

**Emergency Process**

1.  Identify and register the emergency.

2.  Assess severity and immediate impact.

3.  Notify the Human Owner or designated human authority.

4.  Establish the minimum safe scope of corrective action.

5.  Identify the authorized execution path.

6.  Perform the required risk assessment.

7.  Execute only authorized corrective actions.

8.  Verify the result as soon as practical.

9.  Record all actions and evidence.

10. Perform retrospective review.

11. Complete any required follow-up remediation.

**Emergency Governance**

Emergency conditions may justify an abbreviated workflow but do not automatically authorize unrestricted agent action.

The following requirements remain applicable:

- Human authority where required.

- Access-control restrictions.

- Mandatory non-waivable security controls.

- Required technical enforcement.

- Traceability.

- Post-action verification.

If a required approval cannot be obtained, the workflow must follow the applicable emergency governance policy rather than assuming that an AI agent may grant itself authority.

### 5. Rollback and Recovery

When an implementation or deployment causes an unacceptable outcome, the responsible workflow must initiate the appropriate recovery procedure.

The recovery process should:

- Identify the affected version or change.

- Assess operational impact.

- Determine whether rollback is appropriate.

- Obtain required authorization.

- Execute the approved recovery procedure.

- Verify system recovery.

- Record the incident and corrective actions.

Rollback does not automatically close the original engineering activity.

The original issue must remain traceable until its final disposition is recorded.

## 04.7 – WORKFLOW HANDOFFS & CROSS-ROLE COORDINATION

### 1. Purpose

This section defines the coordination requirements that connect workflow stages and specialist responsibilities.

Detailed organizational roles are defined in LAB-03. LAB-04 specifies how those roles participate in the lifecycle.

### 2. Standard Stage Handoffs

| **From**              | **To**                                           | **Handoff Deliverable**                                 |
|-----------------------|--------------------------------------------------|---------------------------------------------------------|
| Request Intake        | Spec Analyst                                     | Registered request and initial context                  |
| Requirements Analysis | Solution Architect                               | Approved requirements and acceptance criteria           |
| Solution Design       | Engineering Orchestrator                         | Approved architecture and design records                |
| Planning              | Developer and relevant specialists               | Assigned tasks, dependencies, and acceptance conditions |
| Implementation        | Test Engineer                                    | Implementation submission and supporting evidence       |
| Testing               | Independent QA                                   | Test results and verification evidence                  |
| Independent QA        | Release Manager and Human Owner                  | QA assessment, evidence package, outstanding findings   |
| Security Review       | Release Manager                                  | Security assessment and clearance status                |
| Integration & Merge   | Release Manager                                  | Merged commit reference and merge approval record       |
| Release Readiness     | Release Manager (staging) and Human Owner        | Release readiness evidence and staging deployment request |
| Staging & Acceptance  | Human Owner or authorized approver               | Staging results and production release request (AP-8)  |
| Deployment            | Documentation Engineer and relevant stakeholders | Deployment record and delivery evidence                 |
| Post-Release Review   | Engineering Orchestrator                         | Closure evidence and follow-up actions                  |

The table describes typical handoffs. The actual sequence may vary according to work type and parallel activities.

### 3. Handoff Requirements

Every material handoff must contain:

- Task or workflow identifier.

- Sending role.

- Receiving role.

- Current stage and status.

- Relevant deliverable.

- Supporting evidence.

- Outstanding issues.

- Dependencies.

- Expected next action.

- Required acceptance conditions.

The receiving role must acknowledge the handoff.

A handoff is complete only when the receiving role has sufficient information and accepts responsibility for the next activity.

### 4. Parallel Execution

Some engineering activities may run in parallel when their dependencies permit.

Examples:

- Security design review and architecture review.

- Test planning and implementation.

- Documentation preparation and implementation.

- Independent review preparation and test evidence collection.

Parallel execution must not create conflicting authoritative versions of requirements, architecture, or implementation artifacts.

The Engineering Orchestrator is responsible for coordinating dependencies and ensuring that required outputs converge before the next controlled transition.

### 5. Unresolved Handoffs

If a receiving role cannot proceed, it must return the task with a documented reason.

Possible reasons include:

- Missing information.

- Incomplete deliverables.

- Invalid assumptions.

- Unresolved defects.

- Missing approval.

- Insufficient permissions.

- Conflicting instructions.

- Unavailable dependencies.

The task must be returned, blocked, or escalated as appropriate.

## 04.8 – WORKFLOW RECORDS & TRACEABILITY

### 1. Purpose

This section defines the minimum records required to reconstruct the lifecycle of an engineering activity.

Traceability must allow the organization to understand what was requested, what was performed, who performed it, how it was verified, and how the final outcome was authorized.

### 2. Required Records

Depending on the work type and applicable governance requirements, the workflow should maintain:

- Engineering request.

- Project and task identifiers.

- Requirements specification.

- Acceptance criteria.

- Architecture and design records.

- Task breakdown and assignments.

- Implementation submissions.

- Test plans and results.

- Defect records.

- Independent QA assessments.

- Security review findings.

- Approval and authorization records.

- Release readiness records.

- Deployment records.

- Incident and rollback records.

- Completion and closure reports.

### 3. Traceability Chain

Material engineering work must preserve the relationship between:

```text
ENGINEERING REQUEST (REQ-ID)
  -> ENGINEERING PACKAGE (EP-ID)
  -> REQUIREMENTS & ACCEPTANCE CRITERIA (approved spec)
  -> ARCHITECTURE & DESIGN (ADR-IDs)
  -> TASK (TASK-ID)
  -> BRANCH (ep-<EP>/task-<TASK>-<slug>)
  -> COMMIT(S) (full SHA, with role/task trailers)
  -> PULL REQUEST
  -> SELF-TEST REPORT & CI RESULTS (on head SHA)
  -> INDEPENDENT QA & SECURITY (on the same SHA)
  -> EVIDENCE PACKAGE (evidence/<EP>/<SHA>/)
  -> APPROVALS (merge, staging, release)
  -> RELEASE & DEPLOYMENT (release tag / artifact ID)
  -> FINAL DELIVERY & CLOSURE
```

Not every minor task requires a separate artifact for every item in the chain.

However, applicable traceability relationships must remain identifiable.

### 4. Record Integrity

Workflow records must:

- Be attributable to an identifiable role or system.

- Reference the relevant project and task.

- Preserve material status transitions.

- Record required decisions and approvals.

- Retain relevant verification evidence.

- Identify material changes and their rationale.

Historical findings and decisions must not be silently overwritten when corrections or reassessments occur.

### 5. Authoritative Records

The organization must identify authoritative sources for:

- Approved requirements.

- Approved architecture.

- Current implementation.

- Verification results.

- Approval records.

- Release status.

- Final documentation.

Where multiple tools or repositories are involved, LAB-06 and LAB-07 must define the technical mechanisms used to maintain consistent records.

Baseline assignment of authoritative records:

| Record | Authoritative location |
|---|---|
| Requests, EPs, tasks, workflow states | GitHub Issues / Projects of the project repository |
| Approved requirements and architecture | `docs/specs/` and `docs/architecture/` on the protected branch |
| Implementation | Protected branch history (full commit SHAs) |
| Self-Test Report, CI results | Pull request and its required status checks |
| QA, security, and model-validation evidence | Branch `factory/evidence`, path `evidence/<EP-ID>/<SHA>/`, plus the corresponding status checks |
| Approvals | GitHub pull-request reviews and protected-environment approvals |
| Release and deployment | Release tags, deployment records, environment history |

## 04.9 – WORKFLOW PERFORMANCE & CONTINUOUS IMPROVEMENT

### 1. Purpose

This section defines how workflow effectiveness is evaluated and improved.

The objective is to ensure that the engineering lifecycle remains efficient, predictable, and reliable without weakening quality or governance.

### 2. Workflow Performance Dimensions

#### 2.1 Flow Efficiency

Measures how effectively work progresses through the lifecycle.

Possible indicators:

- Total lead time.

- Stage duration.

- Waiting time.

- Blocked time.

- Handoff delay.

- Work-in-progress volume.

#### 2.2 Delivery Predictability

Measures the consistency of workflow execution.

Possible indicators:

- Planned versus actual completion.

- On-time delivery rate.

- Schedule variance.

- Dependency-related delays.

#### 2.3 Quality Effectiveness

Measures whether the workflow produces reliable engineering outcomes.

Possible indicators:

- Defect escape rate.

- Rework rate.

- Failed verification frequency.

- Post-release defect frequency.

- Reopened defect rate.

#### 2.4 Governance Effectiveness

Measures adherence to mandatory workflow and approval requirements.

Possible indicators:

- Approval compliance.

- Required evidence completeness.

- Unauthorized transition attempts.

- Quality gate bypass attempts.

- Traceability completeness.

#### 2.5 Operational Resilience

Measures the workflow's ability to recover from unexpected conditions.

Possible indicators:

- Blocker resolution time.

- Incident recovery time.

- Rollback frequency.

- Emergency workflow frequency.

- Recurring incident patterns.

### 3. Workflow Review

Workflow performance should be reviewed periodically and when significant failures occur.

The review should identify:

- Bottlenecks.

- Repeated handoff failures.

- Unnecessary workflow complexity.

- Missing or ambiguous stage conditions.

- Recurring quality problems.

- Governance deviations.

- Improvement opportunities.

### 4. Controlled Workflow Changes

Any material change to the standard engineering lifecycle must be documented and reviewed.

Changes affecting:

- Human approval boundaries.

- Mandatory quality controls.

- Security requirements.

- Separation of duties.

- Access-control requirements.

- Release authorization.

must follow the relevant governance and approval requirements.

Workflow optimization must not weaken mandatory controls.

## 04.10 – ACCEPTANCE CRITERIA

### 1. Purpose

This section defines the conditions under which LAB-04 may be considered complete and accepted.

Acceptance confirms that QuantumSky_Lab has a sufficiently defined standard engineering lifecycle to support workflow implementation and operational validation.

### 2. Structural Acceptance Criteria

| **ID** | **Acceptance Criterion**                                        | **Expected Evidence** |
|--------|-----------------------------------------------------------------|-----------------------|
| AC-01  | Workflow purpose and scope are defined                          | Section 04.1          |
| AC-02  | Standard engineering lifecycle is established                   | Section 04.2          |
| AC-03  | All lifecycle stages have defined objectives and exit criteria  | Section 04.3          |
| AC-04  | Workflow states and transition rules are defined                | Section 04.4          |
| AC-05  | Work types and workflow variants are documented                 | Section 04.5          |
| AC-06  | Change, defect, and emergency workflows are defined             | Section 04.6          |
| AC-07  | Cross-role handoffs are specified                               | Section 04.7          |
| AC-08  | Workflow records and traceability requirements are defined      | Section 04.8          |
| AC-09  | Workflow performance and improvement mechanisms are established | Section 04.9          |
| AC-10  | Acceptance criteria are documented                              | Section 04.10         |

### 3. Operational Acceptance Criteria

The workflow must demonstrate that:

**OA-01 – Request Registration**

Engineering requests can be registered and classified.

**OA-02 – Requirement Control**

Requirements and acceptance criteria can be defined and approved before implementation where required.

**OA-03 – Design Control**

Technical solutions can be reviewed and authorized according to applicable authority boundaries.

**OA-04 – Task Assignment**

Engineering work can be decomposed and assigned to accountable roles.

**OA-05 – Controlled Implementation**

Implementation activities are traceable to approved work.

**OA-06 – Verification**

Testing activities produce identifiable evidence and explicit outcomes.

**OA-07 – Independent Review**

Required independent QA and security assessments can be completed without inappropriate interference.

**OA-08 – Approval Control**

Required approval and authorization conditions are checked before controlled progression.

**OA-09 – Delivery Control**

Deployment and delivery activities are traceable and authorized.

**OA-10 – Closure Integrity**

Work cannot be closed while mandatory completion conditions remain unsatisfied.

**OA-11 – Exception Handling**

Changes, defects, blockers, and emergencies follow documented workflows.

**OA-12 – Traceability**

The lifecycle can be reconstructed from its records and evidence.

### 4. Cross-Document Consistency

LAB-04 must be consistent with:

- LAB-02 governance and policy requirements.

- LAB-03 role definitions and responsibility boundaries.

- LAB-05 quality gate specifications.

- LAB-06 agent configuration requirements.

- LAB-07 technical enforcement mechanisms.

The consistency review must confirm that:

1.  No workflow stage grants authority not defined in LAB-03.

2.  No workflow transition bypasses mandatory governance.

3.  Independent QA remains separate from implementation.

4.  Security review responsibilities remain intact.

5.  Human approval requirements are preserved.

6.  Technical enforcement is not replaced by agent instructions.

7.  Workflow states are consistent with task and handoff records.

8.  Quality gate details remain governed by LAB-05.

9.  Technical implementation remains governed by LAB-06 and LAB-07.

### 5. Required Deliverables

LAB-04 must provide:

- Standard Engineering Lifecycle.

- Lifecycle Stage Definitions.

- Stage Entry and Exit Criteria.

- Workflow State Model.

- Work Type and Workflow Variant Definitions.

- Change Request Workflow.

- Defect Management Workflow.

- Emergency Workflow.

- Handoff and Coordination Requirements.

- Traceability Requirements.

- Workflow Performance Framework.

- Acceptance Criteria.

### 6. Acceptance Decision

The Human Owner is the final authority for accepting LAB-04.

Acceptance may be recorded as:

- **ACCEPTED:** All mandatory acceptance conditions are satisfied.

- **ACCEPTED WITH OBSERVATIONS:** Mandatory conditions are satisfied, with non-blocking improvements remaining.

- **REQUIRES REVISION:** One or more mandatory conditions are incomplete or inconsistent.

- **REJECTED:** The workflow specification has fundamental operational or governance deficiencies.

### 7. Completion Invariant

LAB-04 is complete only when the organization can answer the following questions:

1.  How does an engineering request enter the factory?

2.  How are requirements analyzed and approved?

3.  How is the solution designed?

4.  How is engineering work decomposed and assigned?

5.  How is implementation performed and submitted?

6.  How is the implementation tested and verified?

7.  How are independent quality and security reviews performed?

8.  How are release readiness and authorization established?

9.  How is deployment or delivery performed?

10. How are outcomes reviewed and workflows closed?

11. How are changes, defects, emergencies, and exceptions handled?

12. How can the entire engineering lifecycle be traced and audited?

### 8. Revision Record

| Version | Date | Summary |
|---|---|---|
| 1.0 | 19 Dec 2026 | Initial baseline. |
| 1.1 | 21 Dec 2026 | ADR-0004 (lifecycle document pull requests): S1 and S2 deliverables reach `main` through document pull requests; AP-1/AP-2 recorded by `status: approved` and the Human Owner's review |

**END OF LAB-04**

**Document Status:** Baseline Engineering Workflow Specification

**Governing Principle:**

Every engineering activity within QuantumSky_Lab must follow a controlled, evidence-based, and traceable lifecycle.

Work may progress only when its applicable prerequisites, verification requirements, and approval conditions have been satisfied.

The workflow must preserve human authority, specialist accountability, independent verification, and enforceable technical controls.

**Relationship to Other LAB Documents:**

LAB-04 defines HOW engineering work progresses through the factory lifecycle.

LAB-03 defines WHO performs and owns the work.

LAB-05 defines WHICH mandatory quality controls must be satisfied.

LAB-06 and LAB-07 define HOW workflow requirements are implemented and technically enforced.

LAB-08 verifies WHETHER the factory can operate according to these specifications.
