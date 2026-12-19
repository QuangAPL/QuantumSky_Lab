# Security Review Record — FCP 0.2.0 (addendum to SEC-FCP-0.1.0)

| Field | Value |
|---|---|
| Subject | Changes from FCP 0.1.0: gatekeeper and QA workflows, PR template |
| Date | 19 December 2026 |
| Outcome | PASS WITH OBSERVATIONS |

## Assessment

- **Trust separation (LAB-07 07.2.6).** Untrusted jobs (`ci-run`, `security-scan`, QA `assess`) run PR code with `contents: read` and no identity credential. Gate jobs run factory code pinned by the base-branch `factory.lock`. Only the QA `publish` job holds the ID-QA key, and it runs no candidate code.
- **Forged results.** The gate requires the platform-recorded conclusion of the untrusted jobs in addition to their result files.
- **Supply chain.** All actions pinned to full commit SHAs; Trivy 0.77.0 and Syft 1.58.0 verified against the checksums published in the same release (to be confirmed in the pilot); PyYAML and pip-audit pinned by version.
- **Secrets.** `ANTHROPIC_API_KEY` exists only in the QA `assess` job; a dedicated key with a spend limit is required.

## Observations

- **O-1** The QA assessment job runs candidate code in the same job as the model API key (accepted by LAB-07 07.7.2 with the dedicated-key mitigation). Isolating the application in a separate container is a later FCP improvement.
- **O-2** Release checksums are fetched from the same source as the binaries; they detect corruption, not a compromised release. Pinning expected checksums in the workflow is a follow-up once the pilot has confirmed the file names.
- **O-3** Headless QA uses `--allowedTools`; deny rules and hooks still apply, as verified for interactive sessions in CT-FCP-0.1.0. Repeat CT-10 … CT-12 in CI during the pilot.

## Release conditions

Released for the pilot project only. Not for client repositories until GH-00 and the LAB-08 validation of the GitHub layer are recorded.
