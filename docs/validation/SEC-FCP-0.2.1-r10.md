# SEC-FCP-0.2.1 — Round 10 security review

| Field | Value |
|---|---|
| Subject | Tenth review — control files and CODEOWNERS (fix for Z-01, Z-02, Z-03, Z-07; diff `/home/claude/sec021/round9.diff`) |
| Basis | `/home/claude/sec021/work/factory` HEAD `1cfa965`. The working tree is clean and was not modified. Linux, Python 3, git 2.43. No network. |
| Reviewer | Independent review agent 10 (did not write the change or the earlier reviews) |
| Date | 22 December 2026 |
| Outcome | **FAIL** |

The gatekeeper half of the fix holds:
- **Z-01 is fixed.** Links, gitlinks and regular files named `.claude`/`.github` at any depth are refused, including case and long-s variants.
- **Z-03 is fixed.** `CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`, `.mcp.json` and `CODEOWNERS` are refused anywhere except root `CLAUDE.md` and `.github/CODEOWNERS`. Case variants, long-s variants and links are refused too.

Two items are not closed. Neither remaining finding is High, but each lets the protected thing happen with the check OPEN:
- **Z-07 (CODEOWNERS).** `config_integrity` parses CODEOWNERS with Python's `str.splitlines()` and `str.strip()`. Both treat more characters as line breaks or whitespace than a `\n`-based CODEOWNERS parser does. A task PR can therefore put the one rule inside a comment line, or wrap the owner in a non-ASCII "space". Python sees exactly `* @QuangAPL`, and **all seven checks are OPEN**. GitHub then sees no rule, or an owner that does not exist (**AA-01, Medium**). A CODEOWNERS file over GitHub's size limit, made of comments, also passes (**AA-02, Medium**).
- **Z-02 (session hooks).** HK-03 (Write/Edit) is fixed. HK-02 resolves shell write targets against the project root, not the shell's directory. So `cd src && cp n.md ../AGENTS.md` writes root `AGENTS.md` with **ALLOW**. A `../.mcp.json` or a nested `.claude/skills/*/SKILL.md` can be written the same way (**AA-03, Medium**). Separately, `cp -t DIR`, `--target-directory=` and `cp -r .claude src/` create `src/.claude/` with any content while the hook reports ALLOW (**AA-04, Low**).

Both Z-02 residuals stay in the work tree or the local session. The gatekeeper now refuses them in a PR (Z-01/Z-03 fixed). This matches the accepted "first barrier" status of HK-02 (round-7 O-2: `python3 -c` is ALLOW). AA-03 and AA-04, however, bypass HK-02's own model (`cp` and redirect detection), which the Z-02 fix relies on.

## Method

- Suites (section "Tests"):
  - `python3 -m unittest discover -s tests/tools` → 75 tests, OK.
  - `python3 tests/config/run_hook_tests.py /tmp/r10-sbx` → 201/201 PASS.
- Gatekeeper probes `/home/claude/sec021/r10/gk10.py` reuse `FactoryToolsTest`/`Project` from `tests/tools/test_factory_tools.py`. Each case is a fresh task branch with valid trailers. Cases marked "all seven" also get the QA package, published evidence, CI and security results, and all seven checks are run. Outputs:
  - `gk10.txt` (locations, control files, gitlink)
  - `gk10_codeowners.txt` (C00–C18)
  - `gk10_swallow.txt` (C20–C23)
- Hook probes `/home/claude/sec021/r10/hk10.py` and `hk10b.py` send the PreToolUse JSON to the sandbox's own `guard_paths.py`/`guard_bash.py`. Every ALLOW is then run with `bash -c` in a copy of the sandbox (`/tmp/r10-hk`, `/tmp/r10-hkb`), and the resulting files are listed. Outputs: `hk10.txt`, `hk10b.txt`.
- GitHub's CODEOWNERS parser could not be exercised (no network). Statements about how GitHub reads a file are marked *reasoned*.

## Status of the round-9 findings in scope

| Finding | Status | Evidence |
|---|---|---|
| Z-01 links named `.claude` below another folder | **Fixed** | `gk10.txt`: BLOCKED for `pkg/.Claude -> ../cfg` (F10), regular file `src/.claude` (F14), `.claude/.claude/skills/…` (F15), and links named `src/AGENTS.md`, `.mcp.json`, `CLAUDE.local.md` (F07–F09). Unit tests `test_config_integrity_nested_claude_symlink` and `…nested_and_unlisted_control_files` pass. A gitlink not named `.claude` (`vendor/lib` + `.gitmodules`) is BLOCKED by pr-hygiene (`.gitmodules` is a Git control file). CI checkouts use `actions/checkout` without `submodules:` (default false). |
| Z-02 developer hooks allow nested control files | **Partly fixed** → AA-03, AA-04 | HK-03 Write, developer and test-engineer (`hk10.txt`): DENY for `src/Agents.MD`, `src/agentſ.md`, `src/.CLAUDE/skills/x/SKILL.md`, `src/x/.Mcp.json`, `src/claude.Local.md`, `src/.github/CODEOWNERS` (and the same under `tests/`). HK-02: DENY for `mkdir -p src/.claude/…`, `cp -r tmp src/.claude`, `cp … src/AGENTS.md`, `install -D … src/.claude/…`, `mv -t src/.claude/skills …`, `ln -s ../docs src/.claude`. **Still ALLOW, confirmed by execution:** `cd`-relative `..` targets (AA-03); `cp -t`, `--target-directory=`, `cp -r .claude src/` (AA-04). |
| Z-03 no gatekeeper check for instruction files / `.mcp.json` | **Fixed** | `gk10.txt` F01–F04, F16: `src/Agents.MD`, `src/.MCP.json`, `src/agentſ.md`, `docs/x/claude.LOCAL.md`, `.github/AGENTS.md` are BLOCKED. Directories *named* `CLAUDE.md`/`AGENTS.md` (F05, F06) are OPEN. That is harmless, because Claude Code reads these names only as files. |
| Z-07 CODEOWNERS weakened by a task PR | **Partly fixed** → AA-01, AA-02 | `gk10_codeowners.txt`: an extra rule, `\#` escaped rule, rule hidden after `\x0b`, tab separator, lowercase owner, BOM and trailing NUL are BLOCKED. Root `CODEOWNERS`, `docs/CODEOWNERS`, `Docs/CodeOwners`, `.github/codeowners` and `src/.github/CODEOWNERS` are BLOCKED (`gk10.txt` L1–L5). **Still OPEN:** C01–C11, C14, C20–C23 (AA-01, AA-02). |

## New findings (within Z-01/Z-02/Z-03/Z-07)

### AA-01 — Medium (residual of Z-07) — CODEOWNERS is parsed with a wider line and whitespace model than GitHub's

Location: `checks.config_integrity`:

```python
rules = [l.strip() for l in co.splitlines() if l.strip() and not l.strip().startswith("#")]
if rules != ["* @%s" % owner]:
```

- `str.splitlines()` also breaks lines at `\r`, `\x0b`, `\x0c`, `\x1c`–`\x1e`, U+0085, U+2028 and U+2029.
- `str.strip()` also removes `\x1c`–`\x1f`, U+00A0, U+1680, U+2000–U+200A, U+2028/9, U+202F, U+205F and U+3000.

A CODEOWNERS parser that splits on `\n` and splits fields on ASCII whitespace sees something different from Python.

Reproduction (`gk10_swallow.txt`, `gk10_codeowners.txt`; task PR changes only `.github/CODEOWNERS`):

| Case | Bytes | Python sees | `\n` parser sees (*reasoned*) | Result |
|---|---|---|---|---|
| C21 | `# owners\x0b* @QuangAPL\n` | comment + `* @QuangAPL` | one comment line → **no rules** | **all seven OPEN** |
| C20 | `# …\r* @QuangAPL\r` (CR-only) | comment + rule | one comment line → **no rules** | **all seven OPEN** |
| C22, C23 | `# owners` + U+2028 / `\x1e` + rule | comment + rule | one comment line | config-integrity OPEN |
| C01 | `* @QuangAPL` + U+00A0 | `* @QuangAPL` | owner token `@QuangAPL\u00a0`, an unknown user → line skipped | **all seven OPEN** |
| C04 | `* @QuangAPL\x1c` | `* @QuangAPL` | owner `@QuangAPL\x1c` | **all seven OPEN** |
| C02, C03, C05, C06, C09 | trailing U+3000, `\x1f`, U+0085, U+2028, U+200A | `* @QuangAPL` | malformed owner | config-integrity OPEN |
| C07, C08 | leading U+00A0 / `\x1f` before `*` | `* @QuangAPL` | pattern `\u00a0*`, which matches no path | config-integrity OPEN |
| C11 | CRLF | `* @QuangAPL` | probably fine (most parsers drop `\r`) | OPEN (benign) |
| C14 | invalid UTF-8 in a comment | `errors="replace"` → comment | unknown, possibly a file-level error | OPEN |

Impact:
- The C20/C21 forms are the strongest. They depend only on GitHub splitting lines at `\n` and treating a line starting with `#` as a comment, not on how GitHub treats exotic whitespace.
- After merge, no path has a code owner. Later PRs no longer need the Human Owner's code-owner review.
- The PR itself is still reviewed under the base CODEOWNERS. R-MAIN still requires one approving review. So, as with Z-07, this weakens Layer B; it does not bypass it.

Recommendation:
- Compare bytes, not a parsed view. For example, require that `.github/CODEOWNERS` decodes as strict ASCII (or UTF-8 without BOM).
- Allow only the bytes `\n`, `\t`, and 0x20–0x7E.
- Allow no `\r`.
- Require that every line is either `# …` (printable ASCII) or exactly `* @<owner>`, with exactly one such rule line, and that the file ends with `\n`.
- Simplest: require byte equality with the template that `factory-sync bootstrap` writes, `# LAB-07 07.4.5 - the Human Owner owns every path.\n* @<owner>\n`, or with that rule line alone.
- Add C01, C04, C20 and C21 as unit tests.

### AA-02 — Medium (residual of Z-07) — an oversized CODEOWNERS passes

Reproduction (`gk10_codeowners.txt` C10): the template plus one comment line of 3.2 MB gives **all seven checks OPEN**.
- The size check counts lines, so 1 added line is far below `SIZE_THRESHOLD`.
- The secret scan finds nothing.

GitHub documents that a CODEOWNERS file of 3 MB or more is not loaded (*from GitHub's documentation; not verified live, no network*). The effect after merge is the same as AA-01: no code owners.

Recommendation: cap `.github/CODEOWNERS` at a small size, such as 4 KiB. The byte-exact rule in AA-01 also closes this.

### AA-03 — Medium (residual of Z-02; HK-02) — shell write targets are resolved against the project root, not the shell's directory

Location: `guard_bash.check_write_target` → `fc.rel_path(t, ctx.root)`:
- A relative target is joined to the project root.
- A target that then lies outside the root returns `None` and is not checked at all.

For generic roles, `cd` is not tracked, and the hook input's `cwd` is not used.

Reproduction (`hk10b.txt`, `/tmp/r10-hkb`). Developer role; every command ALLOW and executed:
- `cd src/tmp && cp n.md ../AGENTS.md` → `src/AGENTS.md` created.
- `cd src/tmp && echo '{}' > ../.mcp.json` → `src/.mcp.json`.
- `cd src/tmp && mkdir -p ../.claude/skills/z && cp n.md ../.claude/skills/z/SKILL.md` → nested skill.
- `cd src && cp tmp/n.md ../src/CLAUDE.local.md` → `src/CLAUDE.local.md`.
- test-engineer: `cd tests && cp ../src/tmp/n.md ../tests/AGENTS.md` → `tests/AGENTS.md`.
- Also ALLOW: `cd src && echo x > ../AGENTS.md` (writes the **root** `AGENTS.md`).

The same root cause reaches every governed path, for example root `CLAUDE.md` or `.github/…`. Secret names such as `../.claude/settings.local.json` are still refused by the token-level `is_secret_path` check.

Impact:
- Within the session, instruction files and nested skills are loaded by later Claude Code sessions in that worktree, and by the developer agent itself.
- The gatekeeper refuses them in a PR (Z-01/Z-03 fixed), so this is session-layer only. It is equivalent in effect to the accepted `python3 -c` gap (round-7 O-2). It is reported because the Z-02 fix depends on HK-02 seeing these writes.

Recommendation:
- Deny any generic-role command that contains a `cd`/`pushd` segment (or `-C`/`--directory` options of `tar`/`make`), as the document roles already do.
- Alternatively, resolve relative targets against the tracked directory: start at the hook input's `cwd` and update it for each `cd` segment.
- In either case, treat `rel_path(...) is None` for a relative target as DENY, not as "not my business".

### AA-04 — Low (residual of Z-02; HK-02) — `cp`/`rsync` checks only the last positional argument

Location: `check_tokens`: for `WRITE_LAST_ARG`, only `nonflags(args)[-1:]` is checked.

Reproduction (`hk10.txt`, `/tmp/r10-hk`). Developer role; ALLOW and executed:
- `cp -r .claude src/` → creates `src/.claude/` (a full copy of the FCP agents, skills, rules and `settings.json`). The destination `src/` is not governed, and the governed *source name* becomes the destination name.
- `cp -t src/.claude/skills/architecture-adr src/tmp/kit/SKILL.md` → overwrites that nested skill with attacker text. The `-t` value is not a "last argument".
- `cp --target-directory=src/.claude/skills src/tmp/kit -r` → adds a nested skill `kit`.
- `cd src/.claude/skills && cp -r ../../tmp/kit kit2` → adds `kit2` (AA-03 root cause).
- `cp --parents CLAUDE.md src/` → `src/CLAUDE.md` (a copy of root, but present).
- test-engineer: `cp -r .claude tests/` → `tests/.claude/`.
- `rsync -a .github src/` → ALLOW (not executed: rsync is not installed in the sandbox).

Recommendation:
- For `cp`/`mv`/`install`/`rsync`, also check the values of `-t`/`--target-directory[=]`.
- Check every source whose basename is a control name or contains a governed component: with `-r`, `--parents`, `-R` or a trailing `/` destination, the source name or path becomes part of the destination.
- More simply: for a copy, deny when any argument (source or destination, after `cd` handling) has a governed component.

## Regressions

| Flow | Result |
|---|---|
| Standard template (`factory-sync bootstrap`: root `CLAUDE.md` with the import, `.github/CODEOWNERS` = comment + `* @owner`) | config-integrity OPEN (C00; unit suite) |
| FCP adoption / update by ID-SYNC | Unit tests (sync-branch cases) pass. FCP install paths (`INSTALL_MAP`) contain no last component in `CONTROL_NAMES` and no nested `.claude`/`.github`. |
| Developer work in `src/`, test-engineer in `tests/` | Write `src/ok.py`, `tests/ok.py` ALLOW; hook suite 201/201, including the new "ordinary source file still allowed" case |
| Unit suite | 75 tests OK (72 in round 9 + 3 new) |

## Observations (not findings)

- **O-1 Documented process now impossible.** LAB-09 (line 722) says a Product Owner designation "is reflected in CODEOWNERS". `* @QuangAPL @po` or any second rule is now BLOCKED. Either update LAB-09 or extend the AA-01 byte rule with an explicit, policy-listed owner set.
- **O-2 Fail-safe false positives.** These are refused in task PRs, and by HK-02/HK-03 for developers:
  - vendored code with a `.github/` folder or an `AGENTS.md` (increasingly shipped in packages);
  - test fixtures named `CODEOWNERS` or `CLAUDE.md`;
  - anything below a folder named `.github`.
  
  Acceptable, but worth a note in the deny message or the developer rule.
- **O-3 Platform-only aliases (unchanged from round 9).** These are OPEN in the gatekeeper and ALLOW in HK-03 (`gk10.txt` F12, F13; `hk10.txt`):
  - `.cl\u200caude/` (ZWNJ; equal to `.claude` only on HFS+);
  - `AGENTS.md.` (trailing dot; equal to `AGENTS.md` only through Win32 APIs, and Git for Windows refuses such paths by default).
  
  Not relevant on Linux CI or APFS.
- **O-4 Directories named like control files** (`src/CLAUDE.md/x.md`) are OPEN and Write-ALLOW. Claude Code does not load a directory as an instruction file. Harmless.
- **O-5 Import channel (out of scope; Z-06 deferred).** Claude Code also loads files that an allowed `CLAUDE.md` imports (`@path`). A task PR can change the root `CLAUDE.md` body (Z-06) to import any ungoverned file, so instruction content can still enter through the one allowed location. That is Z-06, not a gap in this fix.
- **O-6 Links to the root** (`src/up -> ..`, `src/cfg -> ../.claude`) are OPEN (F11, F17). They expose only the root configuration itself, not new content. HK-03 resolves `realpath`, so Writes through them are DENY.

## Tests

| Run | Result | Output |
|---|---|---|
| `python3 -m unittest discover -s tests/tools` | 75 tests, OK | `r10/unittest.txt` |
| `python3 tests/config/make_sandbox.py /tmp/r10-sbx` | FCP 0.2.1 installed | `r10/sandbox.txt` |
| `python3 tests/config/run_hook_tests.py /tmp/r10-sbx` | 201/201 PASS | `r10/hooktests.txt` |
| `gk10.py` locations L1–L5 | all BLOCKED | `r10/gk10.txt` |
| `gk10.py` control files F01–F17 | F01–F04, F07–F10, F14–F16 BLOCKED; F05, F06, F11, F12, F13, F17 OPEN (O-3, O-4, O-6) | `r10/gk10.txt` |
| `gk10.py` gitlink G1 | BLOCKED (pr-hygiene, `.gitmodules`) | `r10/gk10.txt` |
| `gk10.py` CODEOWNERS C00–C18 | C12, C13, C15–C18 BLOCKED; C01, C04, C10 all seven OPEN; C02, C03, C05–C09, C11, C14 config-integrity OPEN | `r10/gk10_codeowners.txt` |
| `gk10.py` CODEOWNERS C20–C23 | C20, C21 all seven OPEN; C22, C23 config-integrity OPEN | `r10/gk10_swallow.txt` |
| `hk10.py /tmp/r10-hk exec` | HK-03 control names DENY; `cp -t`, `--target-directory`, `cp -r .claude src/`, `cd`-relative ALLOW and executed | `r10/hk10.txt` |
| `hk10b.py /tmp/r10-hkb exec` | `cd … && … ../AGENTS.md` etc. ALLOW and executed | `r10/hk10b.txt` |

The first full `gk10.py` run stopped at C00, because the unchanged file left nothing to commit. C00–C18 were rerun with `--allow-empty` in `gk10_codeowners.txt`.
