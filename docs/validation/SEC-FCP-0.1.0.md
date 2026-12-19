# Security Review Record — FCP 0.1.0

| Field | Value |
|---|---|
| Subject | Factory Configuration Package 0.1.0 (`factory-config/`) |
| Basis | LAB-06 §06.8.1 (CFG-SEC-01 … CFG-SEC-12), §06.9.6; CT record `CT-FCP-0.1.0.md` |
| Reviewer | Configuration maintainer, prepared with Claude; accepted by the Human Owner |
| Date | 19 December 2026 |
| Outcome | PASS WITH OBSERVATIONS |

## Control assessment

| Control | Implementation in FCP 0.1.0 | Verified by | Result |
|---|---|---|---|
| CFG-SEC-01 Least privilege | Agent `tools` / `disallowedTools`; HK-03 write-scope matrix; unknown roles denied | CT-02, CT-08, CT-09, CT-10, CT-14 | PASS |
| CFG-SEC-02 Secret protection | Deny rules `Read(./.env*)`, `Read(./secrets/**)`; MS-02; HK-02 secret-path detection | CT-05 | PASS |
| CFG-SEC-03 Configuration integrity | Deny `Edit(/.claude/**)` etc.; HK-03 governed paths; `factory.lock` hashes | CT-07, CT-19 (local) | PASS (GitHub part: step 6) |
| CFG-SEC-04 Access control | Identities ID-DEV / ID-QA / ID-SYNC | — | Not yet implemented (LAB-07, step 6) |
| CFG-SEC-05 Change traceability | CHANGELOG, SK-16 record, HK-06 audit log | Audit log reviewed during CT | PASS WITH OBSERVATION (O-2) |
| CFG-SEC-06 External integration control | No plugins or MCP servers in the FCP; WebFetch is an *ask* rule | Settings review | PASS |
| CFG-SEC-07 Sensitive operation approval | `gh pr merge/review`, `gh release`, `gh workflow run`, tag pushes denied (rules + HK-02) | Hook suite | PASS |
| CFG-SEC-08 Security review of configuration changes | This record; SK-16 requires it for future changes | — | PASS |
| CFG-SEC-09 Configuration isolation | `settings.local.json` and logs gitignored; CI uses only committed files | Sandbox install | PASS |
| CFG-SEC-10 Fail closed | `onFailure: block`; hooks exit 2 on malformed input, unknown role, missing library, internal error; preflight | CT-13, CT-18, hook suite | PASS |
| CFG-SEC-11 No bypass mode | `disableBypassPermissionsMode` in managed and shared settings | CT-04 | PASS |
| CFG-SEC-12 Agent identity | HK-02 blocks Git identity changes and `--author` | Hook suite | PASS (identities: step 6) |

## Observations and residual risks

- **O-1 Command analysis is not a sandbox.** HK-02 analyses Bash command text. A determined agent could write files through an interpreter (`python -c`, `node -e`) or obfuscated commands. Backstop: LAB-07 identities, rulesets, and required checks (Layer B). Until step 6, FCP 0.1.0 must not be the only control for work that matters.
- **O-2 Audit gap.** Actions denied by permission rules are not recorded in the hook audit log (rules run before hooks). They remain in the Claude Code transcript. To address in LAB-07 H-09.
- **O-3 Shared runtime subagents.** Built-in subagent types run with an unknown `agent_type`; their Bash and write tools are denied (fail closed). Review roles launched as subagents have no QA context and are denied entirely.
- **O-4 Managed settings scope.** Managed settings on the factory MacBook apply to every Claude Code session on that machine (bypass disabled, `.env` unreadable). Accepted by the Human Owner.
- **O-5 Version dependency.** Hook format and settings keys were confirmed on Claude Code 2.1.353. Re-run CT-01 … CT-19 after Claude Code upgrades that change hooks or permissions (LAB-06 §06.9.5).

## Release conditions

FCP 0.1.0 is released for **factory-internal use: configuration tests and the pilot project** (roadmap steps 5–8). It is not used for client repositories or production deployment until the LAB-07 controls (identities, rulesets, required checks, environments) are in place and validated (LAB-08).
