# factory-checks

Gatekeeper code behind the seven required status checks (LAB-07): `factory/pr-hygiene`, `factory/self-test`, `factory/ci`, `factory/security`, `factory/qa-decision`, `factory/model-validation`, `factory/config-integrity`. Each check reports `success` for OPEN and `failure` for BLOCKED, never `neutral` or `skipped`. Built in roadmap step 5.
