# QuantumSky_Lab — Instructions for Claude (factory repository)

This repository is the **factory itself**: the LAB specifications and the sources of the FCP, the onboarding kit, and the factory tools. It is not a product project. Files here configure work **on** the factory; the FCP that gets installed into projects lives in `factory-config/`.

## Authority
- `docs/lab/` (LAB-01 … LAB-09, LAB-09-POK) is the authoritative specification. Do not contradict it; propose an ADR in `docs/decisions/` when a change is needed.
- Gate catalog: QG-01 … QG-10 and QG-05M (LAB-05). Gate decisions are OPEN or BLOCKED only.

## Working rules
- Work on a branch and open a pull request to `main`; never push to `main`.
- A change to a LAB document updates every cross-reference it affects (§ numbers and ID ranges) in the same pull request.
- This is a **public repository**: never write secrets, credentials, tokens, client names, client data, or client code into any file, commit, or issue.
- Keep documents in English and in Markdown; keep LAB file names unchanged.
- Record FCP and POK releases in `CHANGELOG.md`.

## Layout
See the factory repository structure in LAB-06 (06.2.3) and `README.md`.
