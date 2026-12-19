# ADR-0003: Gate Treatment of FCP Distribution Pull Requests

| Field | Value |
|---|---|
| Status | Accepted (Human Owner, 19 December 2026) |
| Date | 19 December 2026 |
| Decider | Human Owner |
| Affects | LAB-07 §07.5.2, §07.6.5, §07.6.6, §07.7.6; LAB-09 §09.6.3, §09.10 |

## Context

FCP upgrades reach a project as pull requests opened by ID-SYNC (LAB-09 §09.6.3). Such a pull request has no EP, no task, and no Self-Test Report, and Independent QA has nothing product-related to assess. Without a rule, `factory/pr-hygiene`, `factory/self-test`, and `factory/qa-decision` would block every FCP upgrade permanently. The configuration itself is validated once, at FCP release, by CT-01 … CT-20 and the security review (LAB-06 §06.9.6).

## Decision

A pull request is an **FCP distribution pull request** only when all of the following hold:

1. Its author is the ID-SYNC login in `policy.json`.
2. Its branch is `factory/fcp-<semver>`.
3. Every commit in it is authored by the ID-SYNC identity.
4. It changes only `.claude/**`, `.github/**` (except `.github/CODEOWNERS`), and `CLAUDE.md`.

For such a pull request, `factory/pr-hygiene`, `factory/self-test`, and `factory/qa-decision` conclude **NOT APPLICABLE (OPEN)** with this justification. `factory/config-integrity` (every file against the released FCP), `factory/ci`, `factory/security`, and `factory/model-validation` apply unchanged, and R-MAIN still requires the Human Owner's code-owner approval. A pull request that fails any condition is evaluated under the normal rules.

## Consequences

- FCP upgrades remain possible without weakening any gate for product changes.
- A human or ID-DEV cannot use the exemption: authorship and paths are verified from Git history, not from the PR text.
