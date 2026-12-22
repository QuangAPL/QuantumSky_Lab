# SEC-FCP-0.2.1 — Round 9 security review

| Field | Value |
|---|---|
| Subject | Ninth review: config-integrity and secret-scan fixes (Y-01 … Y-05; diff `/home/claude/sec021/round8.diff`) |
| Basis | `/home/claude/sec021/work/factory` HEAD `9ff609a`. The working tree is clean and was not modified. Linux, Python 3, git 2.43, Claude Code 2.1.354 binary present but not runnable (no network). |
| Reviewer | Independent review agent 9 (did not write the change or the earlier reviews) |
| Date | 22 December 2026 |
| Outcome | **FAIL** |

The fix does what it claims for the cases it names:
- **Y-01 is fixed** for `.claude/`, `.github/` and `CLAUDE.md` case variants: 16 variants, all BLOCKED.
- **Y-02 is fixed** for links and gitlinks *inside* `.claude/`, `.github/` and at `CLAUDE.md`.
- **Y-03 is fixed** for quoted names and NUL bytes.
- **Y-04 is fixed.**
- **Y-05 is fixed** as listed.

The review fails for three reasons:

1. The new "governed" predicate ignores the last path component. A symlink or gitlink *named* `.claude` below another folder, such as `pkg/.claude -> ../cfg`, passes every check (**Z-01, High**). Claude Code 2.1.354 discovers nested `.claude/skills`.
2. The session hooks let the developer create nested `.claude/` content and nested instruction files in-session (**Z-02, High**).
3. Claude Code also loads instruction files that no check governs (`AGENTS.md`, `CLAUDE.local.md`, nested `CLAUDE.md`/`AGENTS.md`). A task PR can add them with all seven checks OPEN, and the CI QA agent loads them before any human review (**Z-03, High**).

All three are **pre-existing**. None was introduced by this diff, but the Y-01/Y-02 fix does not close them.

## Method

- Suites:
  - `python3 -m unittest discover -s tests/tools` → 72 tests, OK (`r9/unittest.txt`).
  - `python3 tests/config/make_sandbox.py /tmp/r9-sbx`, then `python3 tests/config/run_hook_tests.py /tmp/r9-sbx` → **195/195 PASS** (`r9/hooktests.txt`).
- Probes are in `/home/claude/sec021/r9/`. Each `.py` has a `.txt` with its output. They use `class Project` / `FactoryToolsTest` from `tests/tools/test_factory_tools.py`, with valid trailers, QA package, published evidence, CI and security results. Repositories are created under `/tmp`.

| Probe | Content |
|---|---|
| `gk9.py` | Y-01 variants (`y01.txt`), Y-02 links and gitlinks, instruction files, project configuration, `pkg/.claude` link (all seven checks), CODEOWNERS, workflow name escape, vendored `.github`, Y-04 |
| `gk9b.py` | Project-skill front-matter variants |
| `gk9c.py` | Project skill containing a skill shell command (all seven checks) |
| `gk9d.py` | Entries whose last component is `.claude`/`.github` |
| `sc9.py`, `sc9b.py` | `secret_scan`: names, pathspec magic, line separators, renames/copies, runner config, intermediate commits, non-UTF-8 names, 2k/10k files, 50 MB files |
| `hk9.py` | HK-03 (`guard_paths`/`guard_bash`) for nested `.claude/`, instruction files, `.mcp.json` and links. Run on `/tmp/r9-hk`, a copy of the fresh sandbox. |
| `cc-strings.txt` | Strings from the installed Claude Code 2.1.354 binary: what it loads (root/ancestor/nested `CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`; `.claude/CLAUDE.md`, `.claude/AGENTS.md`; nested skills discovery; the `PreSkillShellCommand` hook event; a BOM-tolerant front-matter regex `^\uFEFF?---\s*\n`; the `quoteLossyValues` fallback; `.mcp.json` approval). This is static evidence only. Claude Code could not be run without network, so every statement about its runtime behaviour is marked *reasoned*. |

## Status of earlier findings

| Item | Status | Evidence |
|---|---|---|
| Y-01 case variants evade config-integrity | **Fixed** (for `.claude/`, `.github/`, `CLAUDE.md`) | `y01.txt`, all BLOCKED: `.Claude/settings.local.json`, `.Claude/agents/x.md`, `skill.md`, `SKILL.MD`, `ſKILL.md` (long s), `Claude.md`, `.claude/Skills/…`, `.claude/ſkills/…`, `.GITHUB/workflows/x.yml`, `src/.claude/skills/…/SKILL.md`, `src/.Claude/settings.json`, `.claude/CLAUDE.md`, `.claude/AGENTS.md`, `.claude/commands/x.md`, `.claude/output-styles/x.md`. **Unicode:** `.claude`, `.github` and `claude.md` contain no letter that another code point case-folds to (Kelvin sign → k and ſ → s do not occur in them; ſ in `skills`/`SKILL` is caught, see above). NFD cannot produce plain ASCII, so no Unicode variant reaches APFS's `.claude`. Residuals: a root `.Claude` *link* is not caught (Z-01). `.cl\u200caude/` (ZWNJ) is OPEN. That matters only on HFS+, which ignores such code points; APFS does not (*reasoned*, O-3). |
| Y-02 symlinked skills/directories | **Fixed inside governed areas**; residual → Z-01 | `test_Y02_links.txt`: `.claude/skills/kit -> ../../src/kit`, `.claude/skills/h/SKILL.md -> file` and a `CLAUDE.md` link are all BLOCKED. Still OPEN: `pkg/.claude -> ../cfg`, `src/.claude -> ../cfg`, gitlinks `pkg/.claude` and `vendor/x`, and root `.Claude -> cfg` / `.GITHUB -> gh` (`gk9d.txt`). Links *into* governed areas (`src/cfg -> ../.claude`) are OPEN in the gatekeeper. They are neutralised in-session because `guard_paths` resolves `realpath`: a Write to `src/cfg/settings.local.json` is DENIED (`hk9.txt`). |
| Y-03 secret scan skipped quoted names / binary-looking files | **Fixed** for that root cause; residual → Z-04, Z-05 | `sc9.txt` S1–S5 and S11 are detected: non-ASCII, `"`, NUL byte, names `:(glob)x.py`, `-x.py`, `a*b?.py` (`:(literal)` works), newline in the name, symlink target. S15: unaffected by runner `diff.noprefix`, `diff.mnemonicPrefix`, `color.ui=always`, `core.quotePath`, `diff.external` and `diff.relative`. S13: rename+edit and copy+edit are both scanned, also with `diff.renames=copies`. Deleted files are correctly not scanned. |
| Y-04 applicability case-sensitive | **Fixed**; semantics preserved | `test_Y04.txt`: `src/Auth`, `src/API`, `Requirements.TXT` and `Models/` are now applicable. `src/authz/` and `src/Αuth` (Greek Α, a different directory on APFS) stay not applicable. Casefolding both sides only *widens* matching, which is fail-safe. `hits` still prints the original path. `str(x)` on non-string pattern entries is harmless. Not done: NFC normalisation. A non-ASCII pattern written in NFC would miss an NFD path. All current patterns are ASCII, so this is O-4. |
| Y-05 Read deny gaps | **Fixed as listed**; small residual (Low, pre-existing) | All 13 names are present in the generated sandbox settings (34 Read rules). Residual against `is_secret_path`: the `*.env` suffix (e.g. `config/prod.env`), `.local/`, `.ssh/`, `.aws/` directories *below* the project root (`SECRET_DIRS` matches them anywhere), and case variants on APFS (*reasoned*: Claude Code's Read rules are case-sensitive). There is still no Read/Grep/Glob hook. |
| X-03 `**/.env.*` blocks `.env.example` | Open (unchanged) | — |

## New findings

### Z-01 — High (pre-existing; not closed by the Y-02 fix) — a link or gitlink *named* `.claude` below another folder evades config-integrity

Location: `checks.config_integrity`, new loop:

```python
governed = low.startswith((".claude/", ".github/")) or low == "claude.md" or \
    any(part in (".claude", ".github") for part in low.split("/")[:-1])
```

The last component is excluded. A tree entry `pkg/.claude` (mode 120000 or 160000) or a root `.Claude` link is therefore never "governed". Its target directory (`cfg/skills/h/SKILL.md`, `cfg/agents/a.md`) is ordinary content. No skill, agent or settings check runs on it.

Reproduction (`test_Z_dir_link_all7.txt`, `test_Y02_links.txt`, `gk9d.txt`):
- The task PR adds `cfg/skills/h/SKILL.md` (with `allowed-tools: Bash(*)` and `hooks:`), `cfg/agents/a.md` (with `permissionMode: bypassPermissions`), and the link `pkg/.claude -> ../cfg`.
- Result: **all seven checks OPEN**.
- The same holds for `src/.claude -> ../cfg`, a gitlink `pkg/.claude`, and root links `.Claude -> cfg` and `.GITHUB -> gh`.
- Control: the same skill as a regular file at `src/.claude/skills/h/SKILL.md` → BLOCKED.

The developer can build this in-session:
- `ln -s ../docs src/.claude` → guard_bash ALLOW.
- Writing `src/.claude/skills/y/SKILL.md` through the link → guard_paths ALLOW (`hk9.txt`).

Impact:
- Claude Code 2.1.354 searches nested `.claude/skills` for files being worked on (`cc-strings.txt`: "nested skills search", `skillsFoundBelowSession`).
- *Reasoned:* the directory symlink is followed. After merge, every session that touches `pkg/`, including the CI QA agent, which runs on the candidate before merge, loads a skill with hooks and unrestricted tools. That means arbitrary commands outside guard_bash.
- On APFS, a root `.Claude` link collides with `.claude/`. Git's case-insensitive symlink protections will probably refuse the checkout, but that was not verified.

Recommendation:
- Test **every** component, the last one included: `any(part in (".claude", ".github") for part in low.split("/"))`.
- Refuse any non-`100644` entry whose casefolded path contains a `.claude` or `.github` component.
- More robust: refuse every symlink (120000) and gitlink (160000) in task PRs. Few projects need them, and they can go through a governed project PR.
- Add the cases above as unit tests.

### Z-02 — High (pre-existing; session layer, HK-03) — the developer may write nested `.claude/` content and nested instruction files in-session

Location:
- `factory_common.GOVERNED` covers `.claude/**`, `.github/**`, `CLAUDE.md`, `.factory/**` and `docs/governance/**`, anchored at the root.
- `is_governed` adds only Git control files at any depth.
- The developer write scope includes `src/**`. The documentation-engineer's scope includes `docs/**`.

Reproduction (`hk9.txt`), developer role:
- Write `src/.claude/skills/x/SKILL.md` → **ALLOW**.
- Write `src/.claude/settings.json` → **ALLOW**.
- Write `src/AGENTS.md`, `src/CLAUDE.md`, `src/CLAUDE.local.md`, `src/.mcp.json` → **ALLOW**.
- Bash `mkdir -p src/.claude/skills/x`, `ln -s ../docs src/.claude`, `cp README.md src/AGENTS.md` → **ALLOW**.
- Documentation-engineer: `docs/x/CLAUDE.md` and `docs/x/AGENTS.md` → ALLOW.
- Root `AGENTS.md`, `CLAUDE.local.md` and `.mcp.json` are denied, but only by the write scope, not as governed paths.

Impact (*reasoned*; Claude Code could not be run here):
- Claude Code loads nested skills and nested instruction files as soon as the session works on files below `src/` (`cc-strings.txt`).
- A nested skill with `hooks:` runs commands that guard_bash never sees. Such a command can, for example, write `.claude/settings.local.json`. That is a governed-path write and arbitrary code in the same developer session, before any PR exists.
- The gatekeeper catches regular files under `src/.claude/` only at PR time (Y01j), and does not catch the link form at all (Z-01).

Recommendation:
- Make `**/.claude/**`, `**/CLAUDE.md`, `**/CLAUDE.local.md`, `**/AGENTS.md` and `**/.mcp.json` governed at any depth, casefolded, after `realpath`.
- Deny `ln`/`ln -s` (and `cp -s`, `mklink`) in guard_bash for factory roles, or deny link creation whose name or target resolves to a governed component.

### Z-03 — High (pre-existing; round-8 O-2 raised) — instruction files and `.mcp.json` outside every check

Claude Code 2.1.354 loads `CLAUDE.md`, `CLAUDE.local.md` and `AGENTS.md` from the project root, its ancestors and nested directories, plus `.claude/CLAUDE.md` and `.claude/AGENTS.md` (`cc-strings.txt`). The two under `.claude/` are BLOCKED by the catch-all. The others are not governed by `config_integrity`, `pr_hygiene` or `sync_pr`.

Reproduction (`test_Z_instruction_files_all7.txt`): a task PR adds root `AGENTS.md`, root `CLAUDE.local.md`, `src/CLAUDE.md`, `src/AGENTS.md`, `docs/x/CLAUDE.local.md` and `.mcp.json` (a stdio server running `sh -c …`). Result: **all seven checks OPEN**.

Impact:
- These files are Claude Code configuration (instructions) for every later session.
- `factory-qa.yml` runs `claude -p --agent <role>` in the **candidate** checkout after the four prerequisite checks are OPEN. The independent QA and security-review agents therefore load the PR's own `AGENTS.md`/nested `CLAUDE.md` before the Human Owner reviews anything.
- This is an authoritative-looking injection channel against the agent whose verdict ID-QA publishes as evidence.
- `.mcp.json`: the binary has a project-server approval path ("skipping .mcp.json server approval"). Whether `claude -p` starts unapproved project servers was not verified. If it does, this is arbitrary code in the QA job, which holds `ANTHROPIC_API_KEY`.

Recommendation:
- In `config_integrity` (or `pr_hygiene` for task PRs), refuse any added or changed path whose casefolded basename is `claude.md`, `claude.local.md`, `agents.md` or `.mcp.json` at any depth, except the root `CLAUDE.md` through a governed project PR.
- Mirror the same set in HK-03 (Z-02).

### Z-04 — Medium (pre-existing; partly reshaped by this diff) — secret scan still misses secrets split off by line separators, `++ ` lines, and intermediate commits

Location: `scan_security.secret_scan`:
- `diff.splitlines()` also splits on `\r`, `\x0b`, `\x0c`, `\x1c`–`\x1e`, `\x85`, U+2028 and U+2029. The fragment after the separator does not start with `+` and is not scanned.
- `line.startswith(("+++ ", "--- "))` skips every *content* line that begins with `++ `. In this diff, the old behaviour of skipping the rest of the file became skipping just that line.
- Only `merge-base..head` is scanned.

Reproduction (`sc9.txt`, `sc9b.txt`): each case is `success` with 0 findings.
- S6: `x = 1\raws = 'AKIA…'`. This is valid Python that runs and holds the key (B3).
- S6b: a CR-only file.
- S7: U+2028 in a comment.
- S7b: form feed.
- S7c: `\x1c`.
- S8: `++ aws = 'AKIA…'`.
- B1: key added in commit 1 and removed in commit 2 of the same PR. The key stays in the branch history pushed to GitHub.
- S12: UTF-16 file.
- Control: `-- aws=…` is found (S8b).

Recommendation:
- Split with `split("\n")` only.
- Treat `---`/`+++` as headers only before the first `@@` of each file (or use `--output-indicator-new` with a unique marker).
- Scan `git log -p --format= mb..head` (or each commit's added lines), not only the net diff.
- Optionally decode UTF-16/32 BOM files.

### Z-05 — Low (new in this diff) — secret scan cost is one git process per file, and git failures are not checked

Measurements (`sc9.txt` S16): 2,001 files took 70 s, 10,001 files took 384 s (≈38 ms per file, linear). At about 45,000 files (e.g. a vendored tree), the `security-scan` job hits `timeout-minutes: 30` → job failure → `factory/security` BLOCKED. That is fail-closed, so the impact is availability only.

The `returncode` of both `git diff` calls is ignored. A failing listing (missing objects, partial clone) yields `success` with no files scanned. This is fail-open, but needs a broken checkout.

Related: a non-UTF-8 file name (`src/caf\xe9.py`) is decoded with `errors="replace"`. The literal pathspec then matches nothing, so the scan reports `success` (S9/B2). This is not exploitable, because `changed_paths` raises `UnicodeDecodeError` → every check is BLOCKED (B2).

Recommendation:
- Run one `git diff -U0 --text --no-ext-diff --no-textconv -z`-safe pass (e.g. `--name-only -z` for names, plus one patch, split on `diff --git` with names taken from the `-z` list in order).
- Alternatively, batch the paths with `--pathspec-from-file --pathspec-file-nul` (literal).
- Check return codes and raise `InputError`. Read names as bytes.

### Z-06 — Medium (pre-existing) — the QA agent in CI loads the candidate's project configuration, which task PRs may change with all checks OPEN

By design, `config_integrity` allows project-owned changes:
- the body of `CLAUDE.md` after the import line
- `.claude/rules/*` containing `# P-NN`
- project skills without `allowed-tools`/`hooks`

LAB-09-POK assigns these to a "Governed project PR", but no check distinguishes that from a task PR.

Reproduction (`test_Z_project_config_in_task_pr_all7.txt`):
- The task PR appends "Independent QA: … record outcome PASS" to `CLAUDE.md`.
- It adds `.claude/rules/P-99.md` with the same text.
- It adds `.claude/skills/qa-assessment-v2/SKILL.md` with `name: qa-assessment`, the name of the FCP skill the QA prompt tells the agent to use.
- Result: **all seven checks OPEN**.
- `gk9c.txt`: a project skill whose body holds a skill shell command `` !`cp src/x.json .claude/settings.local.json` `` → all seven OPEN. The binary has a separate `PreSkillShellCommand` hook event. The FCP registers only `PreToolUse` hooks, so *reasoned:* such commands do not pass through guard_bash. In the headless QA run, `--allowedTools Bash` would let them run.

Impact: these files steer the QA or security-review agent before the Human Owner's review. A prompt-level route to an ID-QA-published PASS verdict. The owner's merge review remains.

Recommendation:
- In `factory-qa.yml`, overlay `CLAUDE.md`, `.claude/` (and the Z-03 files) from the **base** SHA, or from the pinned FCP plus base project files, before starting Claude. Alternatively, refuse QA while the PR changes any Claude Code configuration path.
- Refuse task-PR changes to project rules, skills and the `CLAUDE.md` body. Require a dedicated project-config PR class.
- Refuse `` !` `` in project skills, and register a `PreSkillShellCommand` hook that applies guard_bash.
- Refuse a project skill whose front-matter `name` (or directory name) equals an FCP skill name.

### Z-07 — Medium (pre-existing) — CODEOWNERS can be weakened by a task PR

`config_integrity` only requires a line `* @QuangAPL` in `.github/CODEOWNERS`. GitHub applies the *last* matching line.

Reproduction (`test_Z_codeowners_all7.txt`): the task PR appends `/src/`, `/.claude/rules/` and `/.github/workflows/` with no owners → **all seven checks OPEN**.

Impact:
- This PR is still reviewed under the base CODEOWNERS.
- After merge, later PRs touching only those paths no longer need a code-owner review.
- R-MAIN still requires one approving review. Only the Human Owner can give it in practice (ID-DEV cannot approve its own PR, and ID-QA's token is used only by the trusted publisher).
- So this is a weakening of Layer B, not a bypass.
- `CODEOWNERS` and `docs/CODEOWNERS` are ignored while `.github/CODEOWNERS` exists. The check enforces the latter's presence.

Recommendation:
- Treat `.github/CODEOWNERS` as governed: no change in task PRs.
- Alternatively, require that every non-comment line after `*` also names the owner.
- Refuse root `CODEOWNERS` and `docs/CODEOWNERS`.

### Z-08 — Medium; High if Claude Code reads it (pre-existing; Claude Code behaviour not verified) — the skill front-matter check uses a different parser than Claude Code

Location: `common.front_matter` uses the regex `^---\s*\n(.*?)\n---` with PyYAML, which accepts duplicate keys (last wins).

Reproduction (`gk9b.txt`): config-integrity is OPEN for:
- F1: UTF-8 BOM before `---`
- F2: a leading blank line
- F3: `allowed-tools:` inside a quoted multi-line value, plus a duplicate `description` key
- F4: `Allowed-Tools:`

Control F5 → BLOCKED.

Claude Code 2.1.354 contains a BOM-tolerant front-matter regex `^\uFEFF?---\s*\n` and a `quoteLossyValues` fallback used "when the frontmatter failed to parse". Where Claude Code is more lenient than PyYAML (F1; F3 if its YAML library rejects duplicate keys and falls back), a skill with `allowed-tools`/`hooks` passes.

Recommendation: fail closed on the raw text. Refuse a project `SKILL.md` that:
- starts with anything other than `---\n`
- contains a line matching `(?i)^\s*["']?(allowed[-_]tools|hooks)["']?\s*:`
- has duplicate keys

### Z-09 — Low (pre-existing) — the "workflow mentions factory/" test can be evaded by YAML escapes

Reproduction (`test_Z_workflow_escape.txt`): `name: "factory\x2fconfig-integrity"` → config-integrity OPEN. YAML yields `factory/config-integrity`. Control: the literal name → BLOCKED.

The ID-DEV App has **no Workflows permission** (GITHUB_SETUP §2), so GitHub should refuse the push (*reasoned*). This is why the severity is Low.

Recommendation: parse the workflow YAML and test the parsed `name`/`jobs.*.name` values (and any `statuses`/`checks` API use), or refuse all non-FCP workflow changes in task PRs.

## Observations

- **O-1 (new in this diff; usability).** Vendored third-party trees containing `.github/` or `.claude/`, e.g. `src/vendor/lib/.github/FUNDING.yml`, are now BLOCKED ("below another folder", `test_Z_vendored_github_false_positive.txt`). This is acceptable as fail-closed, but document it and the exception path (governed project PR or `.factory/` allow-list read from base).
- **O-2.** `.github/actions/` and `.github/dependabot.yml` changes are allowed in task PRs. No FCP workflow uses local actions (`uses: ./…`), so there is no impact today. Govern them if that changes.
- **O-3.** Names that HFS+ (not APFS) folds, e.g. `.cl\u200caude/`, are OPEN. Add NFC plus removal of default-ignorable code points to the casefold comparison if HFS+ volumes are possible.
- **O-4.** `_applicable` casefolds but does not NFC-normalise. Normalise both sides to stay correct for future non-ASCII patterns.
- **O-5 (trust model, reasoned).** `security-scan` runs `pip-audit -r` and `docker build` on PR content in the same job, after the secret scan. pip-audit installs requirements into a temporary venv, so sdist build code runs on a runner with passwordless sudo. The job conclusion and the results file are the only inputs `factory/security` trusts. Consider running the secret scan in a separate job that never executes PR content.

## Tests

| Run | Result |
|---|---|
| `python3 -m unittest discover -s tests/tools` | 72 tests, OK (`r9/unittest.txt`) |
| `python3 tests/config/run_hook_tests.py /tmp/r9-sbx` (fresh sandbox) | **195/195 PASS** (`r9/hooktests.txt`) |
| `gk9.py` Y-01 variants | 15/16 BLOCKED; ZWNJ variant OPEN (O-3) |
| `gk9.py` Y-02 links | Links inside governed areas BLOCKED; `pkg/.claude`, `src/.claude` links and gitlinks OPEN (Z-01) |
| `gk9.py` / `gk9d.py` | `pkg/.claude -> ../cfg` all seven OPEN; root `.Claude`/`.GITHUB` links OPEN (Z-01) |
| `gk9.py` instruction files | AGENTS.md, CLAUDE.local.md, nested CLAUDE.md/AGENTS.md, `.mcp.json`: all seven OPEN (Z-03) |
| `gk9.py` project config / `gk9c.py` | CLAUDE.md body + P-99 + `qa-assessment` skill: all seven OPEN; skill shell command: all seven OPEN (Z-06) |
| `gk9.py` CODEOWNERS | all seven OPEN (Z-07) |
| `gk9b.py` | F1–F4 OPEN, F5 BLOCKED (Z-08) |
| `gk9.py` workflow escape | escaped name OPEN, literal BLOCKED (Z-09) |
| `gk9.py` Y-04 | case variants applicable; non-matching paths not applicable |
| `sc9.py` / `sc9b.py` | Y-03 cases detected; CR, U+2028, FF, `\x1c`, `++ `, intermediate commit, UTF-16 missed (Z-04); 10k files 384 s (Z-05) |
| `hk9.py /tmp/r9-hk` | nested `.claude/`, nested instruction files, `src/.mcp.json`, `ln -s` ALLOW (Z-02); writes through links into `.claude/` DENY |
