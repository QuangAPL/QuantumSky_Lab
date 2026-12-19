# ADR-0001: GitHub Account Model — Personal Account, Public Repositories, GitHub Free

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 19 December 2026 |
| Decider | Human Owner |
| Affects | LAB-07 (07.1.6 PR-01, PR-02, GH-00), LAB-08, LAB-09, LAB-09-POK |

## Context

LAB-07 originally required project repositories to be owned by a GitHub organization (PR-01) on a plan that supports rulesets, CODEOWNERS enforcement, and environment required reviewers (PR-02).

QuantumSky_Lab is operated by a single Human Owner and has no clients yet. The Human Owner wants to run the factory at no cost and to move to a paid plan only when client work requires private repositories.

On GitHub Free, Pro, and Team plans:

- Rulesets and protected branches are available for public repositories; private repositories require a paid plan.
- Environment required reviewers are available only for public repositories.
- Standard GitHub-hosted runners are free and unlimited for public repositories.

Organization teams are not needed, because CODEOWNERS names the Human Owner directly.

## Decision

1. The factory repository (`QuangAPL/QuantumSky_Lab`) and non-confidential project repositories, including the pilot, are **public repositories under the Human Owner's personal account on GitHub Free**.
2. No organization is created at this stage.
3. A repository that holds client code or client data is **private** and is moved to a paid plan before onboarding.
4. Where a private repository's plan lacks environment required reviewers, production deployment uses the compensating release control in LAB-07 07.1.6 (deploy only from an R-TAG-protected release tag created by ID-HUMAN).

## Conditions

- Public repositories never contain secrets, credentials, client data, or client code. Secret scanning with push protection is enabled.
- Workflows for pull requests from forks and outside contributors require approval and receive no secrets.
- GH-00 verifies that repository rulesets on a personal account accept the factory GitHub Apps as bypass actors and expected check sources. If not, the repositories are transferred to a free organization owned by the Human Owner. The specification controls are not weakened.

## Consequences

- The factory's documentation and configuration are publicly readable.
- CI for the factory and the pilot has no runner-minute cost.
- Moving to an organization later is a repository transfer, not a redesign.

## Revisit when

- The first client engagement requires a private repository.
- A second human joins with an approval role.
- GH-00 shows that a personal account cannot meet PR-03 or the ruleset bypass requirements.
