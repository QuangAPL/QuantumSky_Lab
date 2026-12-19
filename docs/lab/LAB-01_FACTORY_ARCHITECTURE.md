# LAB-01 – QUANTUMSKY_LAB FACTORY ARCHITECTURE

**Document ID:** LAB-01  
**Document Title:** Factory Architecture Baseline  
**Version:** 1.0  
**Status:** APPROVED BASELINE  
**Owner:** QuangAPL  
**Repository:** QuantumSky_Lab  
**Approval Date:** 14 December 2026  
**Scope Confirmation:** 19 December 2026 (Section 1.1 and decisions 9–10, confirmed by the Human Owner)

## 1. Purpose

This document defines the high-level architecture of QuantumSky_Lab, a reusable AI Software Engineering Factory.

QuantumSky_Lab is designed to establish a standardized, repeatable, governed, and quality-controlled software engineering capability.

The factory will serve multiple independent software projects, including CRAI Intel, Fraud Agent, and future products.

This document establishes the architectural baseline for subsequent governance, agent organization, workflow, quality assurance, and automation design.

### 1.1 Scope of the Factory

QuantumSky_Lab is a **software factory**: a workshop that turns ideas into tested, released software through a governed process from intake, specification and design to implementation, verification and release. It is **not** a company operating system.

In scope:

- The factory's standards, processes, agent roles, configuration, tooling, quality controls and validation (LAB-01 to LAB-09).
- The production of software and platforms for client domains, in particular Fintech.

Typical factory products compose agents, models, runtimes and services into a solution, are packaged as container (Docker) images, and are consumed through APIs. An example is an eKYC solution combining document OCR, face matching, liveness detection, orchestration agents and an API gateway.

Out of scope:

- Company organization, staffing, human-resources and performance management.
- Business operations of QuantumSky outside software production.
- Any product itself: every product, including any future internal platform, is produced by the factory in its own repository and onboarded through LAB-09.

## 2. Architectural Vision

QuantumSky_Lab is not an individual software product. It is an engineering production system that provides shared capabilities for producing software products.

The factory combines:

- Specialized AI engineering agents.

- Human supervision and approval.

- Standardized engineering processes.

- Reusable technical tools and configurations.

- Automated testing and CI/CD.

- Engineering governance and quality controls.

- Shared knowledge and reusable templates.

Its architectural objective is to separate reusable factory capabilities from project-specific engineering requirements and implementations.

## 3. Architectural Principles

### 3.1 Factory Centralization

Shared engineering standards, governance policies, agent definitions, skills, templates, and workflows are centrally maintained.

### 3.2 Project Independence

Each software project maintains its own repository, source code, business requirements, architecture, test suites, and deployment configuration.

### 3.3 Separation of Responsibilities

Specification, architecture, development, testing, independent QA, security review, and release management have clearly defined responsibilities.

### 3.4 Human-in-the-Loop

Human ownership and approval are mandatory for critical engineering decisions, baseline acceptance, merge authorization, and production release.

### 3.5 Technical Enforcement

Mandatory governance requirements should be enforced through GitHub permissions, branch protection, CI/CD checks, and controlled deployment rather than relying solely on AI instructions.

### 3.6 Evidence-Based Engineering

Engineering decisions and quality assessments must be supported by traceable and reproducible evidence linked to specific code versions.

### 3.7 Reusability and Continuous Improvement

Lessons learned from individual projects should improve shared factory standards without compromising project independence.

## 4. Factory Functional Architecture

QuantumSky_Lab consists of seven functional domains.

### 4.1 Agent Team

Responsible for defining and coordinating specialized engineering roles.

Initial roles:

- Engineering Orchestrator

- Spec Analyst

- Solution Architect

- Developer

- Test Engineer

- Independent QA

- Security Reviewer

- Release Manager

- Documentation Engineer

### 4.2 Workflow Engine

Defines standardized engineering workflows, task transitions, responsibilities, approvals, and required deliverables.

### 4.3 Engineering Governance

Maintains engineering policies, coding standards, security policies, review requirements, release policies, and mandatory quality gates.

### 4.4 Quality Assurance

Defines testing strategies, test evidence, independent QA procedures, defect reporting, and quality acceptance criteria.

### 4.5 Engineering Tools

Provides shared engineering tools and configurations, including:

- Claude Code

- Git

- GitHub

- GitHub CLI

- Docker

- Programming language toolchains

- Testing and security analysis tools

Specific technology choices may differ between projects.

### 4.6 CI/CD and Release

Provides automated build, test, validation, staging, deployment, monitoring, and rollback capabilities.

### 4.7 Knowledge and Templates

Maintains reusable documentation, project templates, specifications, test templates, QA reports, checklists, and engineering knowledge.

## 5. Factory–Project Separation

The architecture establishes two distinct operational layers.

### 5.1 Factory Layer

The factory repository maintains shared engineering capabilities:

- Governance policies

- Agent definitions

- Claude Code rules and skills

- Engineering workflows

- Reusable project templates

- CI/CD templates and scripts

- Quality assurance standards

- Engineering documentation

### 5.2 Project Layer

Each software project maintains:

- Project Charter and requirements

- Business specifications

- Solution architecture

- Data models and API contracts

- Source code

- Test suites

- Project-specific agents or configurations where required

- Deployment and operational configurations

### 5.3 Repository Independence

Each project shall have an independent Git repository and version history.

Factory standards are distributed through controlled templates, versioned configurations, or explicitly approved updates.

A change in the factory repository must not silently modify an existing project's source code or operational behavior.

## 6. Initial Project Portfolio

The initial project portfolio is listed below. Before any of these projects is onboarded, a small disposable pilot project is onboarded to validate the factory and the Project Onboarding Kit (LAB-08, LAB-09).

| **Project** | **Domain**          | **Purpose**                                                   |
|-------------|---------------------|---------------------------------------------------------------|
| CRAI Intel  | Financial AI        | Intelligent financial market and financial trust applications |
| Fraud Agent | Financial Integrity | Fraud detection and investigation capabilities                |

Additional projects may be onboarded using the factory's standardized project initiation process.

## 7. Engineering Lifecycle

The standard engineering lifecycle consists of:

1.  Project Intake

2.  Specification

3.  Architecture and Design

4.  Development

5.  Developer Self-Test

6.  Continuous Integration

7.  Independent QA

8.  Evidence and Review

9.  Merge Approval

10. Staging and Acceptance

11. Controlled Release

12. Monitoring and Continuous Improvement

Project-specific workflows may extend this lifecycle but must not bypass mandatory governance requirements.

## 8. Governance and Authority

The Human Owner retains final authority over:

- Factory architecture and governance baselines.

- Project acceptance and scope decisions.

- Critical architecture decisions.

- Exceptions to mandatory engineering policies.

- Merge and release approvals as defined by the governance policy.

AI agents may analyze, propose, implement, test, and recommend.

AI agents must not independently authorize critical production changes.

## 9. Security and Quality Architecture

The factory shall progressively implement:

- Role-based access control.

- Least-privilege permissions.

- Protected Git branches.

- Mandatory CI checks.

- Independent QA access restrictions.

- Secret and credential protection.

- Dependency and vulnerability scanning.

- Traceable test and QA evidence.

- Controlled staging and production deployment.

- Monitoring and rollback mechanisms.

Security and quality enforcement must be implemented at the appropriate technical layer.

## 10. Implementation Roadmap

The approved factory architecture will be implemented through the following design and engineering work packages:

| **ID** | **Work Package**           | **Expected Outcome**                    |
|--------|----------------------------|-----------------------------------------|
| LAB-01 | Factory Architecture       | Approved architectural baseline         |
| LAB-02 | Engineering Governance     | Governance and policy framework         |
| LAB-03 | Agent Organization         | Agent roles and responsibility matrix   |
| LAB-04 | Engineering Workflow       | Standard engineering lifecycle          |
| LAB-05 | Quality Gate Specification | Mandatory quality controls              |
| LAB-06 | Claude Code Configuration  | Rules, agents, skills, and settings     |
| LAB-07 | GitHub and CI/CD           | Automated engineering enforcement       |
| LAB-08 | Factory Validation         | Verified factory operational capability |
| LAB-09 | Project Onboarding         | Reusable project initialization process |

## 11. Architectural Decisions and Boundaries

The following decisions are approved as the initial architectural baseline:

1.  QuantumSky_Lab is a reusable engineering factory, not a product-specific repository.

2.  Factory and product projects maintain separate repositories.

3.  Shared engineering standards are centrally governed.

4.  AI agent responsibilities must be explicitly separated.

5.  Independent QA must be isolated from development activities and have no source-code write authority during QA.

6.  GitHub and CI/CD provide technical enforcement for mandatory controls.

7.  Human approval remains mandatory for critical engineering decisions and production release.

8.  The factory will be implemented incrementally and validated before onboarding production engineering projects.

9.  QuantumSky_Lab is a software factory, not a company operating system; organizational, human-resources and company-management concerns are outside its scope.

10. Factory products are delivered as independently versioned software components and solutions, typically containerized services exposed through APIs, each in its own repository.

Detailed technical implementation choices will be specified in subsequent documents.

## 12. Acceptance Criteria

LAB-01 is considered accepted when:

- The factory's purpose and scope are clearly defined.

- The seven functional domains are established.

- Factory–Project separation is defined.

- Initial engineering roles are identified.

- The standard engineering lifecycle is documented.

- Governance and human authority are established.

- The implementation roadmap is approved.

**END OF DOCUMENT**

**QuantumSky_Lab – Engineering Software with Discipline, Evidence, and Human Oversight.**
