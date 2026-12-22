# Security Review Record — FCP 0.2.1 draft, round 7 (fixes after round 6)

| Field | Value |
|---|---|
| Subject | Seventh review of the fixes after round 6 (W-01 gatekeeper + HK-02, W-04 staged-blob check, W-05 spec bound to the EP, W-06 Read deny rules, new tests) |
| Basis | `/home/claude/sec021/work/factory` HEAD `46523d1` (round-6 code `1ccead2`; diff `/home/claude/sec021/round6.diff`). Working tree clean and not modified. Linux, Python 3.13, git 2.43.0. No network. |
| Reviewer | Independent review agent 7 (did not write the change or the earlier reviews) |
| Date | 22 December 2026 |
| Outcome | **FAIL** |

The W-04 and W-05 fixes hold. W-01 holds for ASCII path names: case variants, deletions, renames, gitlinks and symlinked directories are all refused. However, `changed_paths()` reads `git diff --name-only` without `-z`. Git therefore quotes every path that contains a non-ASCII byte, `"` or `\` (`core.quotePath` defaults to true). The quoted string starts with `"` and never matches `docs/specs/**`. A task PR can add or rewrite lifecycle documents with Vietnamese (or any non-ASCII) file names, and all seven checks are OPEN (**X-01, High**). Round 6 had already reported this quoting (W-07) for the hook side.

The same root cause also defeats `config-integrity`'s guard against unauthorised additions in `.claude/` and `.github/workflows/`. A task PR can add a skill with `hooks`/`allowed-tools`, an agent with `permissionMode: bypassPermissions`, and a workflow that posts `factory/*` statuses, and all checks are OPEN (**X-02, High**, pre-existing, not introduced by this diff). W-06 is only partly fixed.

## Method

- Suites: `python3 -m unittest discover -s tests/tools` gave 66 tests, OK (`r7/unittest.txt`). `python3 tests/config/run_hook_tests.py /tmp/r7-sbx` (fresh sandbox) gave 185/185 PASS (`r7/hooktests.txt`).
- Probe material is in `/home/claude/sec021/r7/`:
  - `gk7.py` → `gk7.txt`: gatekeeper on the test fixture (`class Project`), W-01 path forms, W-05 link forms, and config-integrity with non-ASCII names.
  - `gk7b.py` → `gk7b.txt`: all seven checks for X-02.
  - `hk_w01.txt` → `hk_w01.out`: HK-02 decisions for developer, test-engineer, release-manager and orchestrator, via `r5/bp5.py`.
  - `w04.sh` → `w04.out`: W-04. Blobs are put into the index directly (standing in for any route), then the spec-analyst's `git commit -m …` goes through HK-02 in `/tmp/r7-ix`, a copy of the sandbox.
- I could not run Claude Code's Read/Grep/Glob tools, GitHub itself, or macOS APFS here. Statements that depend on them are marked *reasoned*.

## Status of the round-6 findings

| Item | Status | Evidence |
|---|---|---|
| W-01 lifecycle documents in task PRs | **Partly fixed**; bypass → X-01 | Refused (`gk7.txt` A4–A6, plus the new unit test): `Docs/SPECS/…`, `docs/Architecture/…`, deletion of the approved spec, `src/.GitAttributes`, a gitlink at `docs/specs/EP-DEMO-0002`, and `docs/specs` replaced by a symlink (the deletions are listed). Renames are covered by `--no-renames` (delete + add). A symlink *outside* the areas that points into them (`src/spec.md → ../docs/specs/…`) is allowed. That is harmless because it changes no document. A gitlink outside the areas with no `.gitmodules` is allowed. **Not refused:** any lifecycle path that git quotes (A1, A2, A3 → OPEN). HK-02 first barrier: `sed -i`, `>`, `>>`, `tee`, `cp`, `mv`, `ln`, `./docs/../docs/…` and upper-case variants are DENY for all four generic roles. `git checkout main -- docs/specs`, `git restore --source=…` and `python3 -c open(…)` are still ALLOW (see O-2; first barrier only, as the comment states). |
| W-02 legacy front-matter forms | Open (not in scope) | Unchanged. |
| W-03 canonical-form usability | Open (not in scope) | Unchanged. |
| W-04 staged blob content at document-role commit | **Fixed** | `w04.out`. Staged approved → DENY. CRLF approved → DENY. No final newline → DENY. Leading newline + approved (the hook strips it) → DENY. 20 MB approved → DENY. `:` and space in the name → checked correctly. 100755 and 120000 → DENY (V-03). Non-UTF-8 → DENY (fail closed). 40 MB draft → ALLOW. `git show :path` does not apply a textconv driver, even one set in `.git/info/attributes` with `diff.tc.textconv` (checked with git 2.43). The `.strip()` + `"\n"` only matters in the safe direction: a leading-whitespace draft is ALLOW in the hook but non-canonical, and so not approved, for the gatekeeper. Residuals → O-3. |
| W-05 spec link bound to the PR's EP | **Fixed** | `gk7.txt` B1–B6. `docs/specs/EP-DEMO-0001/../EP-DEMO-0002/spec.md` passes the prefix test, but `git show base:…/../…` does not resolve `..` → "not on the base branch". `EP-DEMO-00010` → refused (trailing slash). A second link to another EP → refused. Case variant → refused. A symlink spec on base → status None → refused. When no EP id can be derived (no EP context, bad title), the prefix test is skipped, but the PR is already BLOCKED by the title, EP and trailer errors. |
| W-06 Read deny rules | **Partly fixed** | Added: `**/.env`, `**/.env.*`, `**/secrets/**`, `**/*.pem`, `**/*.key`, `./.local/**`, `~/.ssh/**`. They reach the generated project settings (`/tmp/r7-sbx/.claude/settings.json`). Still not mirrored from `is_secret_path` / `SECRET_DIRS`: `**/credentials.json`, `**/service-account.json`, `**/.npmrc`, `**/.pypirc`, `**/.netrc`, `**/.git-credentials`, `**/.pgpass`, `**/.envrc`, `**/id_rsa`/`id_ed25519`/…, `**/*.p12`/`.pfx`/`.jks`/`.keystore`/`.tfvars`/`.ppk`, `**/.claude/settings.local.json`, and above all `~/.config/gh/**` (the `gh` token the factory uses), `~/.aws/**`, `~/.gnupg/**`, `~/.docker/**`, `~/.kube/**`. Still no hook on Read/Grep/Glob (round-6 O-2). *Reasoned:* the Read side cannot be executed here. |
| W-07 non-ASCII names (hook side) | Open; now also a gatekeeper problem → X-01/X-02 | `w04.out` i/j: the commit is DENY on the quoted path through the U-07 scope check. This fails closed. |

## New findings

### X-01 — High — quoted Git paths bypass the W-01 task-PR check (non-ASCII, `"` or `\` in the name)

Location: `fcheck/common.changed_paths()` runs `git diff --name-only --no-renames mb head` without `-z` or `-c core.quotePath=false`, and `checks.pr_hygiene` matches the result with `glob_match(path.casefold(), "docs/specs/**")`.

Reproduction (`r7/gk7.py`, tests A1–A3 → `gk7.txt`). Task PR `ep-0001/task-0001-subtract` from the fixture, with valid trailers, QA package, CI and security results. It also commits:
- `docs/specs/EP-DEMO-0002/đặc-tả.md`
- `docs/architecture/EP-DEMO-0001/kiến-trúc.md`
- `docs/adr/ADR-0009-quyết-định.md`

Each has `status: approved` in canonical form. `changed_paths` returns `"docs/specs/EP-DEMO-0002/\304\221\341\272\267c-t\341\272\243.md"` (with the quotes). Result: `pr-hygiene`, `self-test`, `ci`, `security`, `qa-decision`, `model-validation`, `config-integrity` → **all OPEN, no errors and nothing missing**. The same happens for `docs/charter/c\d.md` and `docs/specs/EP-DEMO-0002/a"b.md` (A3), and for `docs/ſpecs/…` (U+017F, A2). Control A8: with `core.quotepath=false` in the repository config, the same PR is BLOCKED, which confirms the cause.

Impact:
- Any lifecycle document whose name is non-ASCII can be added, rewritten or deleted by a task PR with all checks OPEN, including an existing owner-approved ADR or spec with a Vietnamese file name, which is plausible in this project. Only Layer B, the owner's code review, remains.
- The gatekeeper's own consumers do not read the quoted names as approved specs:
  - `SPEC_LINK_RE` is ASCII-only.
  - The arch precondition tests `.endswith(".md")` on the quoted `ls-tree` output.
- Agents do read them in the working tree, though. HK-03 then treats them as approved, so they are frozen.
- *Reasoned (APFS):* if the owner's case-insensitive file system folds `ſ` to `s`, `docs/ſpecs/EP-DEMO-0001/calculator.md` would overwrite the approved spec on the owner's Mac checkout.

Recommendation:
- Read paths NUL-separated everywhere in `fcheck`:
  - `git diff --name-only -z --no-renames`, `--numstat -z`, `ls-tree -r -z --name-only`.
  - Alternatively, run every gatekeeper `git` call with `-c core.quotePath=false`. `-z` is still preferred, because it also covers newline and tab.
- Apply NFC normalisation and `casefold()` before matching.
- Apply the same in HK-02 (`diff --cached --raw -z`), as round 6 already recommended for W-04/W-07.
- Consider refusing non-ASCII names in the lifecycle and `.claude/` areas outright.
- Add CITs with a non-ASCII, a `"` and a `\` path.

### X-02 — High (pre-existing, same root cause; not introduced by this diff) — config-integrity misses unauthorised `.claude/` and workflow additions with quoted names

Location: `checks.config_integrity`. It builds `tree = set(git ls-tree -r --name-only HEAD)` and then tests `path.startswith(".claude/")` and `path.startswith(".github/workflows/")`. Quoted names start with `"`, so they are skipped.

Reproduction (`r7/gk7b.py` → `gk7b.txt`; `gk7.py` C1 is the control). The task PR adds:
- `.claude/skills/kỹ-năng/SKILL.md` with `allowed-tools: Bash(*)` and `hooks:`
- `.claude/agents/tác-tử.md` with `permissionMode: bypassPermissions`
- `.github/workflows/kiểm-tra.yml`, a workflow that posts `context=factory/pr-hygiene state=success`

Result: **all seven checks OPEN**. Control C1: the same skill under the ASCII name `.claude/skills/plain/` → `config-integrity` BLOCKED ("uses allowed-tools or hooks"). The ASCII workflow control is likewise BLOCKED.

Impact:
- *Reasoned, Claude Code / GitHub not run.* After merge, a project skill or agent with hooks or permission bypass is loaded on the owner's Mac. That is arbitrary code or an unguarded agent.
- The workflow route lets a non-factory workflow publish `factory/*` statuses, if the dev token may push workflow files.
- Layer B (CODEOWNERS review of `.claude/`/`.github/`) still applies.
- `sync_pr`/`doc_pr` also see quoted paths, but there they fail closed: the PR is not classified as sync or doc.

Recommendation: same as X-01 (`ls-tree -z`). Also refuse any `.claude/` or `.github/` change in task PRs in `pr_hygiene`, which is what CODEOWNERS already intends.

### X-03 — Low (regression / usability) — the Read deny `**/.env.*` also blocks `.env.example` and the other safe suffixes

`Read(./**/.env.*)` covers `.env.example`, `.env.sample` and `.env.template`. HK-02 deliberately allows these (`SAFE_ENV_SUFFIXES`), and round 6 recommended keeping them readable. Claude Code deny rules cannot carve out exceptions, so agents can no longer read example configuration. *Reasoned.* Recommendation: either accept this and document it, or replace the `.env.*` rules with explicit names (`.env.local`, `.env.production`, …) and/or a PreToolUse Read hook that uses `is_secret_path`.

## Observations

- **O-1 No hook-level CT for the new HK-02 and W-04 behaviour.** The diff adds only two gatekeeper unit tests, both with ASCII paths. Add the following to `tests/config`:
  - a generic-role shell write to an approvable path,
  - a staged approved blob at a document-role commit,
  - a non-ASCII task-PR path.
- **O-2 HK-02 first barrier gaps** (accepted as "first barrier only"). For all generic roles these are ALLOW: `git checkout <ref> -- docs/specs`, `git restore --source=<ref> docs/…`, and interpreters (`python3 -c`). With `<ref>` set to an agent branch, they write arbitrary content. The gatekeeper (once X-01 is fixed) is the real control. Note also that `ln docs/specs/… src/h.md` is DENY, because the link *source* is treated as a write target. That is a harmless false positive.
- **O-3 W-04 residuals.**
  - Only the staged blob is judged. Demoting an approved document to `draft` in the index, or deleting it (mode `000000`), is ALLOW at commit (`w04.out` c, n). The gatekeeper then refuses the deletion and requires the owner's approval for the demotion, so there is no gate impact.
  - A TOCTOU window remains between the hook's check and `git commit` against a parallel actor in the same clone (round-5 O-5).
  - `git show` is used where `git cat-file blob` would be more robust; no textconv effect was observed.
- **O-4 W-01 scope effects on legitimate flows.**
  - `documentation-engineer` may Write `docs/charter/**` and commit on task branches (`DOC_ROLE_BRANCHES`), but any task PR that touches `docs/charter` is now refused. The role must use a `charter/<slug>` document PR. That is consistent with ADR-0004, but the role instructions should say so.
  - Task PRs can no longer change `.gitattributes` or `.gitmodules` at all (for example LFS or linguist settings). Only the owner can.
  - Developer, test-engineer and release-manager flows are unaffected (`hk_w01.out`): `docs/selftest`, `tests/**`, `docs/test`, `docs/releases`, `CHANGELOG.md`, `docs/plans`, read-only copies of specs to `/tmp`, `git add`/`commit`.
  - The legitimate task PR (A7) is OPEN on all seven checks.
- **O-5 Gatekeeper paths not affected by the diff.**
  - Sync PRs return before the new code.
  - Document PRs are classified before it (`doc_pr`). A document PR with one path outside its area falls through to the task-PR path and is BLOCKED, as before.
  - `model-validation` and `config-integrity` are unchanged. X-02 is a pre-existing defect of `config-integrity`.
- **O-6 Dependency on runner configuration.** Gate decisions for quoted paths currently depend on the runner's `core.quotePath` (A8). Pin it either way so that results are reproducible.

## Tests

| Run | Result |
|---|---|
| `python3 -m unittest discover -s tests/tools` | 66 tests, OK (`r7/unittest.txt`) |
| `python3 tests/config/run_hook_tests.py /tmp/r7-sbx` (fresh sandbox) | 185/185 PASS (`r7/hooktests.txt`) |
| `r7/gk7.py` (21 probes) | W-01 bypass A1/A2/A3 (OPEN); A4–A6, A8 BLOCKED; W-05 B1–B6 BLOCKED; C1 shows the X-02 gap |
| `r7/gk7b.py` | X-02: all seven checks OPEN |
| `r7/hk_w01.txt` × 4 roles | First-barrier DENY as listed; legitimate work ALLOW; gaps in O-2 |
| `r7/w04.sh /tmp/r7-ix` | W-04 cases a–q as listed; textconv not applied |
