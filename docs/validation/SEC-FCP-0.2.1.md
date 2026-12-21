# Security Review Record — FCP 0.2.1 (addendum to SEC-FCP-0.2.0)

| Field | Value |
|---|---|
| Subject | Changes from FCP 0.2.0 to 0.2.1 (ADR-0004): Bash for the document roles (HK-02), approvable documents (HK-03), lifecycle-document PR class in the gatekeeper, `pull_request_review` trigger, R-MAIN `require_last_push_approval: false` |
| Dates | 21–22 December 2026 |
| Method | Six rounds, each by a new independent review agent that had not seen the code or the fixes; every round after the first reviewed the fixes of the round before. Findings were confirmed by running them in sandboxes. |
| Round reports | `SEC-FCP-0.2.1-r1.md` … `SEC-FCP-0.2.1-r6.md` (this folder) |
| Outcome | **Not yet PASS.** Round 6 found no bypass in the ADR-0004 scope (document roles). Its one High finding (W-01) is a weakness of FCP 0.1/0.2 shell roles; it and the Medium findings were fixed after round 6, and those fixes have **not** had an independent review. Release decision: Human Owner. |

## What the rounds found and how it was fixed

| Round | Main findings | Fix |
|---|---|---|
| r1 | HK-02 document-role allowlist bypassable: `#` inside a word, quote confusion (`$( )`, backticks), `VAR=` prefixes (`GIT_EXTERNAL_DIFF`, `GIT_CONFIG_*`), `--upload-pack`, `sort -o`, `cat < .env`, `--body-file`. 6 High. | Strict grammar: one plain command; `$` backtick backslash `!` newline banned everywhere, `; & | < > ( ) { } * ? [ ] ~ # = ^` banned outside quotes; every program, subcommand and option allowlisted. |
| r2 | `grep -r` reads `.env`; `git pull` of a hostile PR branch (symlinks, replaced hooks); `.ENV` on case-insensitive disks; gh URLs to other repositories. 2 High. | No recursion, no `fetch`/`pull`, case-folded secret names, numbered issues/PRs only. |
| r3 | `diff -N <dir>` reads files; `grep -e` clusters; `git switch` to a remote branch; `git add .` stages secrets. 1 High. | **Document roles no longer read files from the shell** (they use Read/Grep/Glob). Bash = git/gh workflow only; `git add` takes named files in the role's write scope; `git switch` only to new or own local branches. |
| r4 | Shell grammar holds (6000-command fuzz, 0 mismatches). HK-03: case-sensitive paths on APFS; `status: approved` via split Edit or quoted YAML. 2 High. | Case-insensitive path matching; approval detection on the resulting content; cwd must be the project root; index checked at commit; `^` banned. |
| r5 | YAML forms (escapes, anchors, block scalars, tags) still read as approved by the gatekeeper; `.gitattributes` re-encoding; renames hide governed deletions. 2 High. | **Canonical front matter**: status is read only from `---` / `key: plain value` lines / `---`, identically in HK-03 and the gatekeeper; Git control files governed; exact Edit simulation or deny; tool-specific inputs. |
| r6 | Document roles: no bypass found; V-01…V-08 fixed. W-01 High: shell roles can write approved documents and a task PR could carry them. W-04, W-05, W-06 Medium. | Gatekeeper refuses lifecycle documents and Git control files in task PRs (W-01); AP-1 spec must belong to the PR's EP (W-05); staged approvable content checked at document-role commits (W-04); Read deny rules for keys, `**/.env*`, `**/secrets/**`, `.local/**`, `~/.ssh/**` (W-06); shell writes to approvable paths refused. |

## Open items

| ID | Item | Proposed handling |
|---|---|---|
| OI-1 | The fixes made after round 6 have no independent review. | A seventh round before release. |
| OI-2 | Shell roles (developer, test-engineer, release-manager, orchestrator) have full Bash; command-text analysis is a first barrier only (LAB-06 06.6.6). Layer B (gatekeeper and the Human Owner's review) is the backstop. | Accept for the pilot; evaluate OS-level sandboxing of agent shells in a later FCP. |
| OI-3 | Hooks are loaded from the work tree; any role with full Bash could check out a branch that replaces them. | Evaluate managed hooks (managed settings) in a later FCP. |
| OI-4 | `agent_session.sh` exports `GH_TOKEN` to the agent's environment (document roles cannot read it any more). | Move to a credential helper the agent cannot print. |
| OI-5 | W-02: projects whose documents use other front-matter forms must be migrated before their next task PR. `qts-pilot-fx` has no lifecycle documents yet. | Migration note in the FCP 0.2.1 release record. |
| OI-6 | W-03: agents cannot use non-ASCII, `@` or `:` in front-matter values, nor write non-`.md` files in document areas. | Accept for 0.2.1; widen with Spec Kit adoption (ADR-0005). |
| OI-7 | S-09: any GitHub user's review re-runs the gatekeeper workflow (no secrets, cannot open a gate). | Accept; restrict the trigger to the Human Owner in a later FCP. |
| OI-8 | A tool test failed once in about fifteen runs under heavy parallel load, not reproduced. | Watch in CI. |

## Tests after all fixes (Human Owner's MacBook, Linux VM)

- Hook-level suite: 185/185 (CT-21 extended with every confirmed probe of rounds 1–6 as a DENY case and the legitimate document-role workflow as ALLOW cases).
- Tool tests: 68/68.
