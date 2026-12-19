# QuantumSky_Lab

## AI Software Engineering Factory

**Version:** 0.1.0  
**Status:** Foundation Setup – specification baseline complete, implementation pending  
**Owner:** QuangAPL

---

## 1. Mission

QuantumSky_Lab is a reusable AI-powered software engineering factory designed to plan, design, build, test, review, secure, and release software products through a disciplined and repeatable engineering process.

The factory combines AI engineering agents, human supervision, software development tools, automated testing, CI/CD pipelines, and engineering governance.

Its purpose is to establish a reliable software production capability that can serve multiple independent projects over time.

## 2. Scope

QuantumSky_Lab is a **software factory, not a company**. Like a workshop with its machines, engineers and production procedures, it holds the standards, roles, tools and quality controls needed to turn an idea into released software.

Its products are software and platforms, mainly for Fintech, that compose agents, models, runtimes and services into a solution, are packaged as Docker images, and are consumed through APIs. An eKYC solution is a typical example.

Every product lives in its **own repository** and enters the factory through the Project Onboarding Kit. Nothing product-specific is kept in this repository.

## 3. Core Principles

1. **Specification Before Coding** – Requirements and acceptance criteria must be reviewed before implementation.
2. **Architecture Before Implementation** – Technical design must be sufficiently clear before development begins.
3. **Separation of Responsibilities** – Development, testing, independent QA, security review, and release management must have distinct responsibilities.
4. **Quality Gates** – Work cannot proceed when mandatory quality conditions are not met.
5. **Evidence-Based Engineering** – Testing and QA decisions must be supported by reproducible evidence.
6. **Human-in-the-Loop** – Humans retain authority over important design, merge, and production release decisions.
7. **Security by Design** – Security, privacy, access control, and auditability are considered throughout the lifecycle.
8. **Reusable Engineering** – Shared processes and templates are reusable across projects without mixing project-specific requirements.

## 4. Engineering Organization

The factory's engineering roles (LAB-03):

- Engineering Orchestrator
- Spec Analyst
- Solution Architect
- Developer
- Test Engineer
- Independent QA
- Security Reviewer
- Release Manager
- Documentation Engineer

Technical specializations (frontend, backend, data, AI/ML, DevOps) are provided as skills, not as additional roles. Human ownership and approval remain central to the engineering governance system.

## 5. Standard Engineering Lifecycle

1. Project Intake
2. Specification
3. Architecture and Design
4. Development
5. Developer Self-Test
6. Continuous Integration
7. Independent QA
8. Evidence and Review
9. Merge Approval
10. Staging and Acceptance
11. Controlled Release
12. Monitoring and Improvement

The detailed lifecycle, states and stages are defined in LAB-04.

## 6. Technology Foundation

- Claude Code – AI engineering environment
- Git and GitHub – Version control, collaboration and technical enforcement
- GitHub Actions – Continuous Integration and automation
- Docker – Packaging of factory products
- Python / TypeScript / other project-specific languages
- Automated testing, security scanning, SBOM and contract-testing tools

Technology choices may vary by individual project.

## 7. Repository Structure

```text
QuantumSky_Lab/
├── README.md
├── CHANGELOG.md            Release history of the factory configuration and onboarding kit
├── CLAUDE.md               Instructions for Claude when working on this repository itself
├── .claude/                Configuration for this repository itself (minimal)
├── .github/                CI for the factory repository
├── docs/
│   ├── lab/                Factory specifications LAB-01 to LAB-09 (single source of truth)
│   ├── decisions/          Architecture decisions about the factory itself
│   └── validation/         Factory validation records (LAB-08)
├── factory-config/         Factory Configuration Package installed into every project (LAB-06)
├── onboarding-kit/         Project Onboarding Kit (LAB-09)
├── tools/
│   ├── factory-sync/       Installs and verifies the factory configuration in projects
│   └── factory-checks/     Code behind the required status checks (LAB-05, LAB-07)
├── tests/
│   ├── config/             Configuration tests CT-01 to CT-20 (LAB-06)
│   └── validation/         Factory validation harness (LAB-08)
└── .local/                 Local runtime data, not committed
```

Each folder has a README describing its purpose; its contents are built as the corresponding roadmap step is implemented. `.github/` is added with the first CI workflow.

## 8. Factory vs. Project Separation

QuantumSky_Lab provides shared engineering standards, agent roles, skills, templates, workflows, tooling and governance.

Each software product maintains its own repository with its own:

- Business requirements and product specifications
- Architecture and design documents
- Source code and data models
- Test suites
- Container images and deployment configuration

Project sequence:

1. A small disposable **pilot project**, to validate the factory and the onboarding kit.
2. First production projects: **CRAI Intel** and **Fraud Agent**.

## 9. Governance

No project may bypass mandatory specification, testing, independent QA, evidence, review, and release requirements.

Technical enforcement through GitHub permissions, branch protection, CI checks, and controlled deployment is preferred over relying solely on AI instructions.

## 10. Documentation

The factory specification set is in [`docs/lab/`](docs/lab/README.md):

| Document | Subject |
|---|---|
| LAB-01 | Factory Architecture |
| LAB-02 | Engineering Governance |
| LAB-03 | Agent Organization |
| LAB-04 | Engineering Workflow |
| LAB-05 | Quality Gate Specification |
| LAB-06 | Claude Code Configuration |
| LAB-07 | GitHub and CI/CD |
| LAB-08 | Factory Validation |
| LAB-09 | Project Onboarding (with the Project Onboarding Kit specification) |

Decisions about the factory itself are recorded in [`docs/decisions/`](docs/decisions/README.md). Repositories are public under a personal GitHub account on GitHub Free; client repositories are private on a paid plan ([ADR-0001](docs/decisions/ADR-0001_GitHub_Account_Model.md)).

## 11. Development Roadmap

- Phase 0 – Environment Preparation
- Phase 1 – Factory Repository Foundation and specifications (LAB-01 to LAB-09) ✔
- Phase 2 – Factory Configuration Package (LAB-06)
- Phase 3 – GitHub and CI/CD controls (LAB-07)
- Phase 4 – Project Onboarding Kit (LAB-09)
- Phase 5 – Factory validation with a pilot project (LAB-08)
- Phase 6 – First production projects

---

**QuantumSky_Lab – Engineering Software with Discipline, Evidence, and Human Oversight.**
