# ADR-0002: Project CI Job and Model Threshold Declarations

| Field | Value |
|---|---|
| Status | Proposed — awaiting Human Owner approval |
| Date | 19 December 2026 |
| Decider | Human Owner |
| Affects | LAB-06 §06.2.4, LAB-07 §07.6.7, §07.6.9, LAB-09 §09.5.3, §09.6.4 |

## Context

LAB-07 requires `factory/ci` to run "the project's configured engineering verification suite" and `factory/model-validation` to compare metrics with thresholds "approved by the Human Owner", without saying where a project declares them. A deterministic gatekeeper needs both declarations in a fixed, governed place that a pull request cannot change for itself.

## Decision

1. `.factory/ci.yaml` declares the project's CI jobs (`jobs: [{name, command}]`) and the list of required jobs (`required: [...]`).
2. `.factory/model-thresholds.yaml` declares the approved model metrics (`metrics: [{name, threshold, comparison}]`) and the approval reference (`approved_by`). It exists only in projects where QG-05M applies.
3. Both are governed paths (CODEOWNERS, Human Owner) and are read by the gatekeeper **from the base branch**.
4. `factory-sync bootstrap` creates `.factory/ci.yaml` with the Python baseline (Ruff, Mypy, Pytest); `factory/config-integrity` requires it.

## Consequences

- A pull request cannot remove a CI job or relax a model threshold; such changes need their own reviewed pull request.
- The model validation report cannot set its own thresholds; reported thresholds are ignored.
