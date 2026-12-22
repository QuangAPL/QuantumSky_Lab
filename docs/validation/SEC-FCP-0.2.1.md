# Security Review Record — FCP 0.2.1 (addendum to SEC-FCP-0.2.0)

| Field | Value |
|---|---|
| Subject | Changes from FCP 0.2.0 to 0.2.1 (ADR-0004): Bash for the document roles (HK-02), approvable documents (HK-03), lifecycle-document PR class in the gatekeeper, `pull_request_review` trigger, R-MAIN `require_last_push_approval: false` |
| Dates | 21–22 December 2026 |
| Method | Six rounds, each by a new independent review agent that had not seen the code or the fixes; every round after the first reviewed the fixes of the round before. Findings were confirmed by running them in sandboxes. |
| Round reports | `SEC-FCP-0.2.1-r1.md` … `SEC-FCP-0.2.1-r10.md` (this folder) |
| Outcome | **No open High finding after round 10.** Ten rounds; every High finding of rounds 1–9 was fixed and re-reviewed. Remaining Medium/Low items are accepted residual risks or planned for FCP 0.3.0 (table below). **Released by the Human Owner on 22 December 2026** with the accepted residual risks below. |

## What the rounds found and how it was fixed

| Round | Main findings | Fix |
|---|---|---|
| r1 | HK-02 document-role allowlist bypassable: `#` inside a word, quote confusion (`$( )`, backticks), `VAR=` prefixes (`GIT_EXTERNAL_DIFF`, `GIT_CONFIG_*`), `--upload-pack`, `sort -o`, `cat < .env`, `--body-file`. 6 High. | Strict grammar: one plain command; `$` backtick backslash `!` newline banned everywhere, `; & | < > ( ) { } * ? [ ] ~ # = ^` banned outside quotes; every program, subcommand and option allowlisted. |
| r2 | `grep -r` reads `.env`; `git pull` of a hostile PR branch (symlinks, replaced hooks); `.ENV` on case-insensitive disks; gh URLs to other repositories. 2 High. | No recursion, no `fetch`/`pull`, case-folded secret names, numbered issues/PRs only. |
| r3 | `diff -N <dir>` reads files; `grep -e` clusters; `git switch` to a remote branch; `git add .` stages secrets. 1 High. | **Document roles no longer read files from the shell** (they use Read/Grep/Glob). Bash = git/gh workflow only; `git add` takes named files in the role's write scope; `git switch` only to new or own local branches. |
| r4 | Shell grammar holds (6000-command fuzz, 0 mismatches). HK-03: case-sensitive paths on APFS; `status: approved` via split Edit or quoted YAML. 2 High. | Case-insensitive path matching; approval detection on the resulting content; cwd must be the project root; index checked at commit; `^` banned. |
| r5 | YAML forms (escapes, anchors, block scalars, tags) still read as approved by the gatekeeper; `.gitattributes` re-encoding; renames hide governed deletions. 2 High. | **Canonical front matter**: status is read only from `---` / `key: plain value` lines / `---`, identically in HK-03 and the gatekeeper; Git control files governed; exact Edit simulation or deny; tool-specific inputs. |
| r6 | Document roles: no bypass found; V-01…V-08 fixed. W-01 High: shell roles can write approved documents and a task PR could carry them. W-04, W-05, W-06 Medium. | Gatekeeper refuses lifecycle documents and Git control files in task PRs (W-01); AP-1 spec must belong to the PR's EP (W-05); staged approvable content checked at document-role commits (W-04); Read deny rules for keys, `**/.env*`, `**/secrets/**`, `.local/**`, `~/.ssh/**` (W-06); shell writes to approvable paths refused. |

| r7 | X-01, X-02 High: gatekeeper read git paths without `-z`, so names with non-ASCII characters, `"` or `\` evaded lifecycle and config rules. | `-z` everywhere paths are parsed; tests with Vietnamese names. |
| r8 | `-z` fix confirmed. Y-01, Y-02 High (pre-existing): config-integrity case-sensitive and blind to symlinks; Y-03 secret scan skipped quoted/binary-looking files; Y-04, Y-05. | Case-insensitive checks; no links or submodules in governed areas; per-file text-mode secret scan; more Read deny rules. |
| r9 | Y-01…Y-05 fixed. Z-01, Z-02, Z-03 High (pre-existing): nested `.claude`, `AGENTS.md`, `CLAUDE.local.md`, `.mcp.json`, nested `CLAUDE.md` unchecked; Z-07 CODEOWNERS could be weakened; Z-04, Z-05, Z-06, Z-08, Z-09 Medium/Low. | Human Owner chose to fix Z-01, Z-02, Z-03, Z-07 now: control folders and files only at their root locations (gatekeeper and hooks); CODEOWNERS exactly `* @owner`. |
| r10 | No High. Z-01, Z-03 fixed; AA-01, AA-02 Medium (CODEOWNERS parser differences, size); AA-03, AA-04 Medium/Low (developer shell `cd`/`cp -r` evade HK-02; refused by the gatekeeper in any PR). | AA-01, AA-02 fixed (ASCII, no CR or control characters, under 4 KB, lines split on `\n`). AA-03, AA-04 are instances of OI-2. |

## Open items

| ID | Item | Proposed handling |
|---|---|---|
| OI-1 | The fixes made after round 6 have no independent review. | Human Owner approved a seventh round (22 December 2026). Round 7 found X-01/X-02 (git path quoting), fixed; round 8 confirmed the fix and found Y-01…Y-05 (pre-existing config-integrity and secret-scan gaps), fixed; round 9 reviews those fixes. |
| OI-2 | Shell roles (developer, test-engineer, release-manager, orchestrator) have full Bash; command-text analysis is a first barrier only (LAB-06 06.6.6). Layer B (gatekeeper and the Human Owner's review) is the backstop. | **Accepted for the pilot by the Human Owner (22 December 2026).** Evaluate OS-level sandboxing of agent shells in a later FCP. |
| OI-3 | Hooks are loaded from the work tree; any role with full Bash could check out a branch that replaces them. | **Accepted for the pilot by the Human Owner (22 December 2026).** Evaluate managed hooks (managed settings) in a later FCP. |
| OI-4 | `agent_session.sh` exports `GH_TOKEN` to the agent's environment (document roles cannot read it any more). | Move to a credential helper the agent cannot print. |
| OI-5 | W-02: projects whose documents use other front-matter forms must be migrated before their next task PR. `qts-pilot-fx` has no lifecycle documents yet. | Migration note in the FCP 0.2.1 release record. |
| OI-6 | W-03: agents cannot use non-ASCII, `@` or `:` in front-matter values, nor write non-`.md` files in document areas. | Accept for 0.2.1; widen with Spec Kit adoption (ADR-0005). |
| OI-7 | S-09: any GitHub user's review re-runs the gatekeeper workflow (no secrets, cannot open a gate). | Accept; restrict the trigger to the Human Owner in a later FCP. |
| OI-8 | A tool test failed once in about fifteen runs under heavy parallel load, not reproduced. | Watch in CI. |
| OI-9 | Deferred by the Human Owner to FCP 0.3.0: Z-04 (secret-scan line-separator and UTF-16 gaps), Z-05 (secret scan one process per file), Z-06 (CLAUDE.md body, project rules and skills, skill shell lines loaded by the CI QA agent), Z-08 (skill front-matter parsing variants), Z-09 (escaped check names in non-factory workflows). | FCP 0.3.0 plan. |
| OI-10 | The single-rule CODEOWNERS conflicts with the Product Owner designation described in LAB-09; vendored folders with their own `.github` or `AGENTS.md` are refused (fail-safe). | Decide in FCP 0.3.0 together with the Merge Steward ADR. |

## Tests after all fixes (Human Owner's MacBook, Linux VM)

- Hook-level suite: 201/201 (CT-21 extended with every confirmed probe of rounds 1–6 as a DENY case and the legitimate document-role workflow as ALLOW cases).
- Tool tests: 78/78.
