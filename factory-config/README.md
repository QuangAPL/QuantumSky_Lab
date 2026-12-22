# Factory Configuration Package (FCP) — Source

Source of the FCP defined in LAB-06. `tools/factory-sync` installs it into project repositories and pins it in each project's `.claude/factory.lock` (D4). Released: **FCP 0.2.1** (22 December 2026, pilot project only), **FCP 0.2.0** (19 December 2026, pilot) and **FCP 0.1.0** (factory-internal). 0.2.1 adds lifecycle document pull requests (ADR-0004) and the hardening from ten security review rounds; see `docs/validation/CT-FCP-0.2.1.md` and `SEC-FCP-0.2.1.md`. 0.2.0 added the gatekeeper and QA workflows. `factory-sync` installs only released versions, read from the commit that released them.

```text
factory-config/
├── fcp.json                     Version, compatibility, inventory, install map
├── CLAUDE.factory.md            Factory instructions, imported by each project's CLAUDE.md
├── .claude/
│   ├── settings.json            Baseline shared settings (LAB-06 §06.6.4)
│   ├── rules/                   R-01 … R-09 (§06.3)
│   ├── agents/                  AG-01 … AG-09 (§06.4)
│   ├── skills/                  SK-01 … SK-16 with templates (§06.5)
│   ├── hooks/                   HK-01 … HK-06 + factory_common.py (§06.6.6)
│   └── profiles/                development / review / release / ci (§06.6.7)
├── managed/managed-settings.json   MS-01 … MS-03 for factory machines and CI runners (§06.6.2)
└── github/                      PR template, issue forms, state labels, workflows/ (gatekeeper); CODEOWNERS template
```

## Hooks

| ID | Script | Event | Role |
|---|---|---|---|
| HK-01 | `session_guard.py` | SessionStart | Audit; protected-branch warning; review-session candidate-SHA check |
| HK-02 | `guard_bash.py` | PreToolUse Bash | Blocks force push, protected pushes, merges/reviews/releases, identity changes, secret reads, download-to-shell; review roles: no mutating Git, no installs, writes only to `.evidence-out/` |
| HK-03 | `guard_paths.py` | PreToolUse Edit/Write/NotebookEdit | Write-scope matrix by role; governed paths; approved documents |
| HK-04 | `post_edit_check.py` | PostToolUse Edit/Write | Ruff format and lint feedback (Python) |
| HK-05 | `deliverable_check.py` | SubagentStop | Self-Test Report (developer) / evidence (independent-qa) completeness |
| HK-06 | `audit_event.py` | ConfigChange, SessionEnd | JSON-lines audit log |

Hooks use the Python 3 standard library only, have no network access, and fail closed: malformed input, an unknown `agent_type`, a missing library, or an internal error blocks the call (exit code 2), in addition to `onFailure: "block"`.

**Review sessions (D5).** Start Independent QA or Security Review in a fresh clone detached at the candidate SHA, and provide that SHA:

```bash
git clone <repo> qa-<sha> && cd qa-<sha> && git checkout --detach <SHA>
FACTORY_CANDIDATE_SHA=<SHA> claude --agent independent-qa --settings .claude/profiles/review.json
```

HK-01 records the review context; HK-02 and HK-03 deny every tool call if the context is not VALID (CT-12).

## Known limits of FCP 0.1

- HK-02 analyses command text. It is a strong first barrier, not a guarantee; LAB-07 identities, rulesets, and required checks are the backstop.
- Agents spawned as built-in subagent types (for example `general-purpose`) have an unknown `agent_type`, so their Bash and write tools are denied. Delegate only to the nine factory agents.
- HK-04 covers Python only.
- Hook formats (`args`, `onFailure`) and settings keys follow LAB-06 and must be confirmed against the installed Claude Code version by CT-01 … CT-20.
