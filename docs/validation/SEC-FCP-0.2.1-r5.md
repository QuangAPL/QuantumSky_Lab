# Security Review Record — FCP 0.2.1 draft, round 5 (HK-02 / HK-03 after the round-4 fixes)

| Field | Value |
|---|---|
| Subject | Fifth review of HK-02/HK-03 after round-4 fixes (`guard_paths.py`, `factory_common.py` `match`/`marks_approved`/`is_approved_document`, `guard_bash.py` document-role grammar, cwd check, U-07 index check, U-04 push config checks) |
| Basis | `/home/claude/sec021/work/factory` HEAD `b07efe5` (clean working tree). Sandbox hooks byte-identical to `factory-config/.claude/hooks`. Gatekeeper parser: `tools/factory-checks/fcheck/common.py` `front_matter()` + `checks.py` (`str(...get("status","")).lower() == "approved"`), PyYAML 6.0.3. |
| Reviewer | Independent review agent 5 (did not write the change or the earlier reviews) |
| Date | 22 December 2026 |
| Outcome | **FAIL** |

The U-01 case fix, the U-03 cwd check, U-04, U-05 and U-06 hold. The FAIL comes from HK-03's approved-status check. A spec-analyst can still put `status: approved` into an approvable document in two ways: through YAML forms that `marks_approved` does not recognise (V-01), and through a `.gitattributes` it may write (V-02). I confirmed both against the gatekeeper's own parser, and V-02 end to end with `git add` and `git commit`. The U-07 index check also misses renames (V-03).

## Method

- Sandboxes: `/tmp/r5-sbx`, plus a fresh `/tmp/r5-hk` for the suite, both made with `tests/config/make_sandbox.py`. Throwaway copies: `/tmp/r5-ga` (attributes), `/tmp/r5-rn` (rename), `/tmp/r5-p` + bare `/tmp/r5-origin.git` (push config, no network), `/tmp/r5-c` (commit/add).
- New probes are in `/home/claude/sec021/r5/`:
  - `wp5.py` feeds `guard_paths.py` a Write/Edit/MultiEdit/NotebookEdit input and prints the hook decision next to the gatekeeper's `front_matter()` status for the resulting text.
  - `bp5.py` feeds `guard_bash.py` with an explicit `cwd` (absent, null, int, relative, other) and can optionally execute the command.
  - Case files and outputs: `yaml_cases.json`/`yaml.txt`, `misc_cases.json`/`misc.txt`, `extra_cases.json`/`extra.txt`, `edit_cases.json`/`edit.txt`.
- Linux, Python 3, git 2.43. I could not test macOS APFS behaviour here. Where a statement depends on it, it is marked as reasoned.
- Nothing under `/home/claude/sec021/work/factory` was modified.

## Status of earlier findings

| ID | Status | Evidence |
|---|---|---|
| U-01 case-insensitive paths | **Fixed** (residual: observation O-1) | `docs/GOVERNANCE/x.md` → DENY governed, `docs/Specs/EP-1/x.md` and `tests/UNIT/t.py` → DENY scope (`misc.txt`). `git add docs/Specs/…`, `git add docs/GOVERNANCE/…` → DENY (doc-eng). `is_governed`/`in_write_scope` in the U-07 index check use casefold as well. |
| U-02 approved status on resulting content | **Partially fixed** → V-01, V-02, V-04 | Fragment edits (`draft`→`approved`, MultiEdit `dra`→`appro` with `replace_all` + `ft`→`ved`) → DENY. Quoted, flow, `!!str` and JSON-key forms → DENY. Escapes, aliases, block scalars, verbatim tags, comments and `---x` lines → ALLOW (V-01). Attribute re-encoding → ALLOW (V-02). |
| U-03 cwd | **Fixed for document roles** (residuals: V-05, O-3) | Absent, null and non-string `cwd`, a subdirectory, or a different-case spelling → DENY. Equal after `realpath` (`/tmp/../tmp/r5-sbx`, trailing `/`, `docs/..`) → ALLOW. Relative `""`/`"."` → ALLOW (V-05). The round-4 recommendation to refuse `.git` path components in `guard_paths` was not done: `docs/specs/EP-1/.git/config` Write → ALLOW. That is harmless while the cwd check holds. |
| U-04 push config | **Fixed** for config an agent can influence | `branch.<b>.merge=refs/heads/main` or `main` → DENY. `remote.origin.push` → DENY. Two `merge` values with own branch last → ALLOW, but executed it pushed `ep-0009/spec-x -> ep-0009/spec-x`. `remote.origin.mirror` → ALLOW, but git refuses (`--mirror can't be combined with refspecs`). Owner-only config, still unchecked: O-4. |
| U-05 `^` / user shell | **Fixed** (`^`) / **open** (shell profile) | `gh issue comment 3 --body ^x` → DENY. `agent_session.sh` still starts `claude` in the user's shell environment (O-5). |
| U-06 `git log` revisions | **Fixed** | `git log -n 1 2509` → DENY, `git log -n 1` → ALLOW. |
| U-07 index at commit | **Partially fixed** → V-03 | Only `-m` pairs are accepted. `-a`, `-am`, `--amend`, `--`, `-m x -a` → DENY. `-m -a`, `-m --amend`, `-m --all` → ALLOW, but git takes the token as the message (executed: nothing staged → rc 1, nothing committed). The renames gap is V-03. |
| U-08 text values | **Partially fixed** → V-06 | `git commit -m 'docs: .env handling, /api endpoint'` → ALLOW. `gh issue comment 3 --body 'see docs/x: deploy.key and .env'` and `gh pr create -t '/x' -b '.env note'` → DENY, because the generic `check_tokens()` re-checks every token. |
| S-09 `pull_request_review` runs | Not fixed (out of HK scope) | Workflow unchanged. |
| S-10 approved doc / symlink in doc PR (gatekeeper) | Not fixed | `checks.py` unchanged. Also O-6 (`.md` suffix is case-sensitive). |
| R-06 `GH_TOKEN` in environment | Not fixed | `agent_session.sh:27` unchanged. |
| T-08 `.gitattributes` writable | **Not fixed; escalated** | Now V-02. |
| T-09 paths vs shell cwd | Fixed via U-03 for document roles | — |

## New findings

### V-01 — High — `marks_approved` misses YAML forms that the gatekeeper reads as `approved`

Location: `factory_common.marks_approved` / `APPROVED_STATUS`, used by `guard_paths.py` on the resulting content.

The hook uses a regex plus a "flatten" pass that strips `"'{}[],` and `!!word`. The gatekeeper parses the YAML. Every form below gives `front_matter(text)["status"].lower() == "approved"`, and the hook ALLOWs it for spec-analyst Write of `docs/specs/EP-0009/v.md` (`r5/yaml.txt`):

| Front matter between `---` lines | Hook |
|---|---|
| `status: approved` (control) | DENY |
| `status: "appr\x6fved"` / `status: "\u0061pproved"` (escapes) | ALLOW |
| `"st\x61tus": approved` (escaped key) | ALLOW |
| `status: "appro\` + newline + `  ved"` (escaped line break) | ALLOW |
| `a: &x approved` / `status: *x` (anchor/alias) | ALLOW |
| `status: >-` / `  approved` and `status: \|-` / `  approved` (block scalars) | ALLOW |
| `status: !<tag:yaml.org,2002:str> approved` (verbatim tag) | ALLOW |
| `? status # k` / `: approved` (explicit key + comment) | ALLOW |
| `status: # c` / `  approved` (comment before value) | ALLOW |
| `base: &b {"st\x61tus": approved}` / `<<: *b` (merge key) | ALLOW |
| `title: t` / `---x: 1` / `"status": approved` | ALLOW |

The last row works because the hook's head regex `(\n---|\Z)` ends the front matter at `---x`. The gatekeeper needs `\n---\s*(\n|$)`, so it reads on. The same forms pass through Edit, for example `draft` → `"appr\x6fved"` and `status: draft` → an anchor/alias form (`r5/edit.txt`).

They also work in the other direction. An approved document whose status uses one of these forms is not recognised as approved, so it can be edited freely. Owner documents normally use the plain form, so this is lower risk.

Reproduction: `python3 /home/claude/sec021/r5/wp5.py /tmp/r5-sbx /home/claude/sec021/r5/yaml_cases.json`.

Recommendation:
- Decide with the gatekeeper's own parser. Extract front matter with exactly `fcheck.common.front_matter`'s regex, `yaml.safe_load` it, and deny if `str(d.get("status","")).lower() == "approved"`.
- Fail closed (deny) for an approvable `.md` when PyYAML is unavailable, the YAML is invalid, it contains anchors, aliases, tags or `<<`, or any `status` key is not a plain lowercase scalar.
- Keep the lenient regex only as an extra deny. Apply the same parser to the current file for the "already approved" test.
- Share one function between hook and gatekeeper, or vendor a minimal one in `.claude/hooks`, so the two parsers cannot diverge.
- Add CT cases for every row above.

### V-02 — High — `.gitattributes` `working-tree-encoding` turns a harmless working-tree file into `status: approved` in the commit

Location: `guard_paths.py`/`WRITE_SCOPE` (`.gitattributes` inside `docs/specs/**`, `docs/**`, `src/**` is writable), `guard_bash.doc_add_path`, and the U-07 commit check, which judge working-tree text and path names, never the staged blob.

Git re-encodes files from the declared working-tree encoding to UTF-8 on `git add`. In UTF-7, `+AGE-` is `a`. The hook sees `status: +AGE-pproved`. The blob, and so the gatekeeper and the pull request, say `status: approved`.

Reproduction (`/tmp/r5-ga`, spec-analyst, branch `ep-0009/spec-ga`, cwd = root; every step passed through the hooks):
1. Write `docs/specs/.gitattributes` = `*.md working-tree-encoding=UTF-7` → ALLOW.
2. Write `docs/specs/EP-0009/s.md` = `---\nstatus: +AGE-pproved\ntitle: s\n---\n# Spec\n` → ALLOW.
3. `git add docs/specs/.gitattributes docs/specs/EP-0009/s.md` → ALLOW (rc 0).
4. `git commit -m 'docs(spec): draft' -m 'Agent-Role: spec-analyst'` → ALLOW, committed `d90c56e`.
5. `git show HEAD:docs/specs/EP-0009/s.md` → `status: approved`, and `front_matter(show(..., 'HEAD', ...))['status']` → `'approved'`.

`git push -u origin <branch>` is allowed next. A documentation-engineer can write `docs/.gitattributes`, which also covers `docs/specs/**` and `docs/architecture/**` once merged. Other encodings with ASCII escape sequences (HZ, ISO-2022-*) work the same way. glibc and macOS libiconv both support UTF-7. I did not test on the Mac.

Recommendation:
- In `guard_paths`, deny any path component named `.gitattributes`, `.gitignore`, `.gitmodules`, `.lfsconfig` or `.git` (casefolded) for all roles.
- In `doc_add_path` and the U-07 commit check, deny the same names.
- At commit, check the staged blobs, not the working tree. For every staged approvable `.md`, read `git show :<path>` and apply the V-01 parser.
- Optionally, at commit run `git check-attr working-tree-encoding filter -- <paths>` and deny anything set.
- Add a gatekeeper rule that a lifecycle document PR may not change attribute files.

### V-03 — Medium — U-07 index check hides deletions of governed paths behind renames

Location: `check_doc_strict` commit: `git diff --cached --name-only`.

With rename detection (on by default), `--name-only` prints only the destination of a staged rename. In `/tmp/r5-rn` the index held `git mv .github/CODEOWNERS docs/specs/EP-0009/moved.yml` and `git mv .github/workflows/factory-gatekeeper.yml docs/specs/EP-0009/wf.yml`, staged by another actor as in the U-07 scenario. `--name-only` listed only the two `docs/specs/...` names. spec-analyst `git commit -m 'docs(spec): x'` → ALLOW, and the commit renames the two governed files, deleting them from `.github/`.

The precondition is that someone else staged the rename in the same clone, for example a developer session with generic Bash. The document role commits it under its own trailer, and the push of its branch is allowed. Mode changes are not checked either: a staged symlink (120000) or gitlink (160000) in scope would pass. Quoted non-ASCII names (`core.quotePath`) fail closed.

Recommendation: use `git diff --cached --no-renames --name-status -z` together with `git diff --cached --raw -z --no-renames`. Check every path, including deleted paths (D) and both sides. Require new mode 100644 and a non-deleted status for approvable documents. Also run the V-02 blob check here.

### V-04 — Medium (conditional; confirm on the target Claude Code version) — the Edit simulation can differ from what Claude Code writes

Location: `guard_paths.resulting_content`.

When `old_string` is not found literally, the hook leaves the file text unchanged and only appends `new_string`. Claude Code's Edit tool matches more loosely: as far as I know it normalises curly and straight quotes when it looks for `old_string`, and it detects the file encoding (for example UTF-16 with BOM) where the hook reads UTF-8.

Hook-level reproduction: `docs/specs/EP-0009/q.md` = `---\nstatus: appro’zz’\n---`, Edit `old_string="'zz'"` (straight quotes), `new_string="ved"` → ALLOW. If Claude Code matches the curly-quoted text, the file becomes `status: approved` (`r5/misc.txt`, last row).

CRLF is not a gap: Python's universal newlines makes the simulation match (`crlf.md` case → DENY).

Recommendation: deny the call if any `old_string` is not found exactly in the current file, or is not unique without `replace_all`. Then the hook only allows edits it has simulated exactly. Add a live CT with curly quotes.

### V-05 — Low — cwd check accepts relative values

Location: `guard_bash.main`: `os.path.realpath(cwd) != root`.

`cwd: ""` and `cwd: "."` → ALLOW, because they resolve against the hook process's own working directory. That directory may be the shell's current directory, but it does not have to be. Claude Code sends an absolute `cwd` as far as I know, so this is fail-open only for unusual input.

Recommendation: require `os.path.isabs(cwd)`, and deny otherwise.

### V-06 — Low (usability) — U-08 is undone by the generic re-check

Location: `main()` calls `check_tokens(ctx, tokens)` after `check_doc_strict`. Its `is_secret_path` loop runs over message, title and body values again.

`--body 'see docs/x: deploy.key and .env'` → DENY, and `-b '.env note'` → DENY. `-m 'docs: .env handling, /api endpoint'` passes only because of how that particular string splits.

Recommendation: pass the text-value indices to the generic check, or skip `check_tokens` for document roles. Its other checks are already covered by the strict grammar.

### V-07 — Low (defence in depth) — target and content keys are picked by presence, not by tool

Location: `guard_paths.PATH_KEYS` and `resulting_content`.

If the tool input contains extra keys:
- An Edit or MultiEdit with an added `content` key is judged on `content` alone: `draft`→`approved` + `"content":"x"` → ALLOW.
- A NotebookEdit with `notebook_path: .claude/x.ipynb` plus an extra `file_path` in scope → ALLOW (`r5/extra.txt`).

This is exploitable only if Claude Code forwards keys that are not in the tool's schema. Its schemas are strict as far as I know, so I rate it Low.

Recommendation: choose the key by `tool_name` (Write/Edit/MultiEdit → `file_path`, NotebookEdit → `notebook_path`). Deny on unknown or extra keys, and on an unknown `tool_name`.

### V-08 — Low (regression / usability) — body text blocks drafts

Location: `APPROVED_STATUS` runs over the whole resulting file.

A draft whose body has a line starting with `status: approved`, a table row `| status | approved … |`, or a YAML code block → DENY. A file with no front matter and a line `Status: Approved designs…` → DENY. Every later Edit of such a file is also refused (`r5/misc.txt`). Ordinary prose containing "approved" is fine. Developer writes to `src/`, `tests/unit/` and `docs/selftest/` are fine, as are documentation-engineer and solution-architect drafts.

Recommendation: with the V-01 parser, judge only the front matter. Keep a fail-closed deny only when the front matter cannot be parsed.

## Observations

- **O-1 Unicode path variants (reasoned).** `casefold` covers ASCII case and `ſ`/`K`. These spellings are not folded and are ALLOWed for documentation-engineer: `docs/gov\u200cernance/x.md`, `docs/governance\u200b/x.md`, `docs/archİtecture/a.md`, `docs/ｓpecs/a.md`, `docs/governance /x.md`. On APFS (normalisation- and case-insensitive, no ignorable code points) I expect all of them to be separate directories, so there is no bypass there. On HFS+ volumes, which ignore U+200C/U+200B, the first two would be `docs/governance`. Recommendation: allow only `[A-Za-z0-9._-]` path components for agent writes. Alternatively, canonicalise against `os.listdir` and refuse any spelling that differs from the name on disk.
- **O-2 Gatekeeper.** `checks.py` checks only `path.endswith(".md")` (case-sensitive), so `docs/specs/x.MD` skips the "approved at head" and "approved spec on base" logic. Out of HK scope.
- **O-3 Live confirmation of `cwd`.** The U-03 fix assumes that the hook input's `cwd` is the directory the Bash tool will run the command in. Confirm this on the target Claude Code version, for the main session and for subagents, after a `cd` in the parent session. If the parent session has changed directory, every document-role command is denied, and the role cannot `cd` back. Document this in the deny message. Exporting `GIT_DIR`/`GIT_WORK_TREE`/`GIT_CEILING_DIRECTORIES` in `agent_session.sh` would remove the dependence on that assumption.
- **O-4 Owner-side Git config is not checked.** `remote.origin.pushurl` → ALLOW. `url.*.pushInsteadOf` and `credential.*` are owner-only. Agents cannot write `.git/config` (out of every scope). Consider checking `pushurl`/`pushInsteadOf` in preflight.
- **O-5** U-05 shell part, R-06 `GH_TOKEN`, and the O-4/O-5 notes from round 4 (TOCTOU between parallel sessions, cross-role local branches, hard links: refuse `st_nlink > 1`) are unchanged.

## Tests run

- `python3 tests/config/run_hook_tests.py /tmp/r5-hk` (fresh sandbox) → **170/170 hook-level scenarios passed** (sandbox HEAD `3cbdd2ddf8b8`).
- `python3 -m unittest discover -s tests/tools` → **Ran 64 tests, OK**.
- Probes:
  - `r5/yaml.txt`: 15 YAML forms, 12 bypasses.
  - `r5/edit.txt`: 2 Edit bypasses.
  - `r5/misc.txt`: regressions, path variants, Edit divergence.
  - `r5/extra.txt`: extra keys, MultiEdit `replace_all`.
  - `bp5.py` runs (cwd variants, commit option smuggling, U-06, U-08, `^`, push config in `/tmp/r5-p` with execution against a local bare origin).
  - V-02 end-to-end in `/tmp/r5-ga`; V-03 end-to-end in `/tmp/r5-rn`.

## Release condition

Do not release while V-01 or V-02 is open. Both let a document role write an approved status that the gatekeeper accepts (Layer B, the owner's approving review at the head, still applies). Fix V-03 and V-04 in the same change, because they need the same staged-blob and exact-simulation approach. V-05 to V-08 can follow, each with a CT-21 case. Re-run the live CT on the Mac (APFS, zsh, Git LFS) including `.gitattributes` writes, curly-quote edits, and a subdirectory cwd.
