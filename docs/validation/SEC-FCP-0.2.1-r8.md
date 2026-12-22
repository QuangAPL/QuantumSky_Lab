# SEC-FCP-0.2.1 — Round 8 security review

| Field | Value |
|---|---|
| Subject | Eighth review: the git path encoding fix (X-01/X-02, `-z` parsing in `fcheck` and HK-02; W-06 Read deny rules; new tests) |
| Basis | `/home/claude/sec021/work/factory` HEAD `09e36eb` (diff `/home/claude/sec021/round7.diff`). Working tree clean and not modified. Linux, Python 3, git 2.43. No network. |
| Reviewer | Independent review agent 8 (did not write the change or the earlier reviews) |
| Date | 22 December 2026 |
| Outcome | **FAIL** |

The `-z` fix is correct and complete for the code it touches. `changed_paths`, `numstat`, `tree_paths` (arch precondition, `config_integrity`) and the HK-02 `git diff --cached --raw -z` all read paths verbatim. Non-ASCII, NFD, `"`, `\`, tab, newline, control characters, leading/trailing spaces and 4,000-character paths are refused in task PRs and at document-role commits. These gatekeeper results no longer depend on `core.quotePath` (repo config or `GIT_CONFIG_PARAMETERS`, either value). **X-01 and X-02 are fixed.**

The review still fails. Two **pre-existing** `config-integrity` gaps let a task PR add Claude Code configuration with all seven checks OPEN:

- **Y-01:** case variants such as `.Claude/settings.local.json`, `.Claude/agents/…` and `.claude/skills/x/skill.md`. On the owner's case-insensitive APFS volume these become `.claude/…`.
- **Y-02:** a project skill delivered through a symlink. This works on any platform.

Neither comes from this diff. Both meet the High definition (factory configuration changed through a task PR, every check OPEN). One path parser that the fix did not cover remains: `scan_security.secret_scan` still reads quoted `diff` headers (**Y-03**).

## Method

- Suites:
  - `python3 -m unittest discover -s tests/tools` gave 68 tests, OK (`r8/unittest.txt`).
  - `python3 tests/config/make_sandbox.py /tmp/r8-sbx` then `python3 tests/config/run_hook_tests.py /tmp/r8-sbx` gave 189/189 PASS (`r8/hooktests.txt`).
- Probes are in `/home/claude/sec021/r8/`. They use the `class Project` fixture from `tests/tools/test_factory_tools.py`, sandboxes are under `/tmp`, and each has a `.txt`/`.out` file with its output:
  - `gk8.py` → `gk8.txt`: X-01/X-02 re-runs, encoding variants, `core.quotePath`, case variants, secret scan. Unittest also re-ran the inherited fixture tests (OK).
  - `gk8b.py`: NUL-byte file vs the secret scan, and security applicability with case variants.
  - `gk8c.py`: full `config-integrity` error lists.
  - `gk8d.py`: `.Claude/` against all seven checks, with a forced-add control.
  - `gk8e.py`: symlinked skill against all seven checks.
  - `prov8.py`: `evidence.provenance` with quoted names.
  - `hk8.sh /tmp/r8-hk`: HK-02 index check, run through `r5/bp5.py`. `/tmp/r8-hk` is a copy of the fresh sandbox.
- **Inventory of git path parsing** in `tools/factory-checks/` (`fcheck/*.py`, `gatekeeper.py`, `pr_context.py`, `scan_security.py`, `run_ci_jobs.py`), `tools/factory-sync/factory_sync.py` and `factory-config/.claude/hooks/*.py`:

| Location | Git output | Status |
|---|---|---|
| `common.changed_paths` (used by `sync_pr`, `doc_pr`, `doc_hygiene`, `pr_hygiene`, `_applicable`, `config_integrity`) | `diff --name-only --no-renames -z` | OK, verbatim |
| `common.numstat` | `diff --numstat --no-renames -z`. Records are `a\td\tpath`; `split("\t", 2)` keeps tabs in the path. No 3-field rename records because of `--no-renames`. | OK (`gk8.txt` A2) |
| `common.tree_paths` (arch precondition, `config_integrity`) | `ls-tree -r --name-only -z` | OK. The mode is ignored → Y-02. |
| `guard_bash.check_doc_strict` commit | `diff --cached --raw --no-renames --no-ext-diff -z`; `zip(fields[0::2], fields[1::2])`. Empty output → no pairs. Trailing NUL → the trailing `""` is dropped. | OK (`hk8.out` 0–16) |
| `evidence.provenance` | `log --name-status --no-renames` (no `-z`) | Not exploitable. The decision uses only the status letter (`A\t`). Quoting cannot forge a line, because newline and tab are always C-quoted. Modification and deletion are detected for names with newline, `"` and non-ASCII (`prov8.txt`). Only the messages show quoted names. |
| `checks.sync_pr` | `log --format=%an%x00%ae` | Identities only. Not a path. |
| `scan_security.secret_scan` | `diff -U0` patch headers `+++ b/…` | **Not fixed → Y-03** |
| `scan_security.images` | `glob` on the working tree | Not git output |
| `pr_context.py`, `run_ci_jobs.py`, `gatekeeper.py` | none (gh API / shell jobs) | n/a |
| `factory_sync.py` | `status --porcelain` (emptiness only), `cat-file -e`, plumbing with paths from the FCP manifest | n/a |
| other hooks | `rev-parse`, `symbolic-ref`, `config --get` | n/a |

- **Decoding.** `common.git` and `fc.git_raw` use `text=True`. A non-UTF-8 name raises `UnicodeDecodeError` (a `ValueError`). In the gatekeeper this becomes BLOCKED via `run()`/`main()`. In the hook, `git_raw` returns None and the commit is denied, or `git show :<mis-decoded>` fails and is denied (`hk8.out` 16). Both fail closed.

## Status of earlier findings

| Item | Status | Evidence |
|---|---|---|
| X-01 lifecycle documents with quoted names in task PRs | **Fixed** | `gk8.txt` A1. All six round-7 reproductions (`đặc-tả`, `kiến-trúc`, `quyết-định`, `docs/ſpecs`, `a"b`, `c\d`) are listed verbatim and `pr-hygiene` is BLOCKED. A2: newline, tab, leading space, `\x01` and a 4,000-character path → 5/5 refused. A4: an NFD name (stored as NFD bytes) → refused, because the prefix is ASCII. A5: BLOCKED with `core.quotePath` true and false in the repo config, and with `GIT_CONFIG_PARAMETERS` → the result no longer depends on the runner (round-7 O-6 resolved for these checks). A3: `docs/specs\n/x.md` is OPEN. That is correct, because it is a different directory on every file system. |
| X-02 `config-integrity` with quoted names | **Fixed** (encoding); other gaps → Y-01, Y-02 | `gk8c.txt` C1: `.claude/agents/tác-tử.md`, `.claude/agents/a\nb.md`, the `.claude/skills/kỹ-năng/SKILL.md` hooks, and `.github/workflows/kiểm-tra.yml` mentioning `factory/` are all reported. |
| HK-02 / W-04 / W-07 hook side | **Fixed** | `hk8.out`. Approved blobs with non-ASCII, `"`, `\`, tab, newline, leading `:`, `0:` and very long names → DENY. Newline-name draft → ALLOW. Newline or non-ASCII under `.claude/` or `src/` → DENY (U-07 scope). 100755 → DENY. `core.quotePath=false` → DENY. Non-UTF-8 name → DENY. Empty index → ALLOW. |
| W-06 Read deny rules | **Partly fixed** | Added: `~/.config/gh/**`, `~/.aws/**`, `**/credentials.json`, `.npmrc`, `.netrc`, `.git-credentials`, `id_rsa*`, `id_ed25519*`, `*.p12`, `*.pfx`, `settings.local.json`. They reach the generated sandbox settings (21 Read rules). Still not mirrored from `is_secret_path`: `.envrc`, `.pypirc`, `.pgpass`, `service-account.json`, `id_dsa`, `id_ecdsa`, `*.jks`, `*.keystore`, `*.tfvars`, `*.ppk`, `~/.gnupg/**`, `~/.docker/**`, `~/.kube/**` → Y-05. Still no Read/Grep/Glob hook. *Reasoned:* the Read side cannot be executed here. |
| X-03 `**/.env.*` blocks `.env.example` | Open (unchanged) | The rule is still present. Accept and document it, or replace it with explicit names. |

## New findings

### Y-01 — High (macOS, the production platform; pre-existing) — case-variant `.claude/` paths evade `config-integrity`

Location: `checks.config_integrity` compares paths case-sensitively:
- `path.startswith(".claude/")`
- `startswith(".claude/agents/", …)`
- `path.endswith("SKILL.md")`

`pr_hygiene` casefolds the lifecycle areas but does not look at `.claude/` at all.

Reproduction (`gk8d.txt`, `gk8.txt` C2/C3, `gk8c.txt` C2). The task PR uses the fixture with valid trailers, QA package, CI and security results, and commits:
- `.Claude/settings.local.json`, containing `permissions.allow: ["Bash(*)"]`, `defaultMode: bypassPermissions` and `hooks`. `.gitignore` ignores only `.claude/settings.local.json`, so `git add -A` picks up the variant.
- `.Claude/agents/helper.md` with `permissionMode: bypassPermissions`.
- `.claude/skills/helper/skill.md` with `allowed-tools: Bash(*)` and `hooks:`.

Results:
- All seven checks are **OPEN**.
- Control: the same `settings.local.json` force-added under `.claude/` → BLOCKED ("unexpected file in .claude/").
- Control: `.claude/Skills/h3/SKILL.md` → BLOCKED, because the catch-all covers subdirectory case.

Impact (*reasoned, no Mac here*):
- On APFS (case-insensitive), `git pull`/checkout writes `.Claude/…` into the existing `.claude/` directory. The owner's next Claude Code session then loads `.claude/settings.local.json` (hooks run arbitrary commands, and permissions are widened) and the bypass agent.
- Claude Code opening `SKILL.md` gets `skill.md`, which loads a skill with hooks.
- A new `Claude.md` collides with `CLAUDE.md` and may replace the instructions on disk, because git writes `Claude.md` after `CLAUDE.md`.
- Only Layer B, the CODEOWNERS review, remains.

Recommendation:
- In `config_integrity`, compare `unicodedata.normalize("NFC", p).casefold()` for every prefix and name test: `.claude/`, `.github/`, `skill.md`, `claude.md`, `claude.local.md`.
- Refuse any tree path whose casefolded form collides with another path or with a governed name.
- In `pr_hygiene`, refuse every task-PR change whose casefolded path starts with `.claude/` or `.github/`, or that is `claude.md`/`claude.local.md`. This repeats the round-7 recommendation.

### Y-02 — High (pre-existing) — a project skill delivered through a symlink evades the skill check

Location: `config_integrity` reads `show(head, path)` for `.claude/skills/**/SKILL.md`. For a symlink (mode 120000) that is the link target text, which has no front matter. A symlink *directory* under `.claude/skills/` is a single tree entry that neither ends with `SKILL.md` nor hits the catch-all. The mode from `ls-tree` is never looked at.

Reproduction (`gk8e.txt`). The task PR adds:
- `src/kit/SKILL.md` and `src/notes/skill.txt`, each with `allowed-tools: Bash(*)` and `hooks:`
- `.claude/skills/kit -> ../../src/kit` (120000)
- `.claude/skills/helper/SKILL.md -> ../../../src/notes/skill.txt` (120000)

The checkout resolves `.claude/skills/kit/SKILL.md` to the hook skill. All seven checks are **OPEN**.

Impact (*reasoned:* Claude Code follows symlinks when it discovers skills): after merge, a skill with hooks and unrestricted tools loads on every platform. That is arbitrary code or an unguarded tool set. The same applies to `.claude/rules/`. There the P-xx test also reads the link text and so refuses it, but only by accident.

Recommendation: use `ls-tree -r -z` with modes. Refuse any mode other than 100644 under `.claude/`, `.github/`, `CLAUDE.md` and the lifecycle areas: no 120000, 100755 or 160000. Alternatively, refuse all `.claude/` changes in task PRs (Y-01).

### Y-03 — Medium — the secret scan skips files whose names git quotes; the result depends on `core.quotePath`

Location: `scan_security.secret_scan` parses `git diff -U0` and keeps a file only when the header is `+++ b/…`. Git writes `+++ "b/\303…"` for non-ASCII, `"`, `\`, tab and newline. `path` then becomes None and every added line of that file is skipped. The call passes neither `--no-ext-diff` nor `--no-textconv` nor `--src/dst-prefix`. Runner settings such as `diff.noprefix`, `diff.mnemonicPrefix` or `diff.external` therefore change the result.

Reproduction (`gk8.txt` S1–S3):
- `src/cấu_hình.py` containing an AWS key and a password assignment → `secret_scan` returns `success`, no findings.
- `src/a"b.py` → `success`.
- The same file with `core.quotePath=false` → `failure`.
- ASCII control `src/config.py` → `failure`.
- Related (`gk8b.txt` S5): a text file with a NUL byte (`src/settings.py`) is shown as "Binary files differ", so it is also `success`. The same NUL trick counts as 0 lines in `numstat` (size threshold).

Impact: an agent can commit, and on a public repository publish, credentials without `factory/security` noticing. This does not meet the High definition (it is a missed scan, not a secret read).

Recommendation: list the files with `diff --name-only -z --no-renames`, read each new blob with `git cat-file blob` (bytes), and scan its added lines with `--no-ext-diff --no-textconv -c core.quotePath=false --src-prefix=a/ --dst-prefix=b/`. Alternatively, scan whole blobs. Do not skip "binary" blobs that decode as text. Pin `-c core.quotePath=false` on every remaining non-`-z` git call.

### Y-04 — Medium (macOS; pre-existing) — `security_relevant_paths` (and model-validation applicability) match case-sensitively

Location: `_applicable` → `match_any(p, app[key])`. The patterns are `src/auth/**`, `src/api/**`, `infra/**`, …

Reproduction (`gk8b.txt` S6): a task PR adding `src/Auth/login.py` → `factory/security` OPEN, "NOT APPLICABLE". Control `src/auth/login2.py` → BLOCKED (awaiting security review).

Impact (*reasoned*): on APFS, `src/Auth/login.py` is `src/auth/login.py`. Security-relevant code merges without the security review (QG06).

Recommendation: casefold and NFC-normalise both sides in `_applicable`.

### Y-05 — Low — W-06 residual Read deny names

Missing: `.envrc`, `.pypirc`, `.pgpass`, `service-account.json`, `id_dsa*`, `id_ecdsa*`, `*.jks`, `*.keystore`, `*.tfvars`, `*.ppk`, `~/.gnupg/**`, `~/.docker/**`, `~/.kube/**`.

*Reasoned:* Claude Code's Read rules are probably case-sensitive, so `.ENV` or `Secrets/` on APFS may not match.

Recommendation: generate the Read deny list from `SECRET_NAMES`/`SECRET_EXT`/`SECRET_DIRS`, or add a PreToolUse hook on Read/Grep/Glob that calls `is_secret_path`.

## Observations

- **O-1 Remaining configuration dependencies.**
  - `git diff`/`numstat` in `fcheck` still honour runner config such as `diff.ignoreSubmodules=all`, which hides gitlink changes.
  - Pin `-c diff.ignoreSubmodules=none -c core.quotePath=false` on all gatekeeper git calls (defence in depth).
- **O-2 Instruction files outside `.claude/`.** `CLAUDE.local.md` and nested `**/CLAUDE.md` are not covered by `config-integrity`. *Reasoned:* nested `.claude/skills` in subdirectories may also be discovered by recent Claude Code versions. Consider these in the Y-01 rule.
- **O-3 Tests.**
  - The new unit and CT tests cover only non-ASCII names.
  - Add cases for: newline/tab names (gatekeeper and hook), `.Claude/` case variants, symlinked skills, and a secret scan with a non-ASCII file name.
- **O-4 Provenance messages** print C-quoted names (`prov8.txt`). Cosmetic only.

## Tests

| Run | Result |
|---|---|
| `python3 -m unittest discover -s tests/tools` | 68 tests, OK (`r8/unittest.txt`) |
| `python3 tests/config/run_hook_tests.py /tmp/r8-sbx` (fresh sandbox) | 189/189 PASS (`r8/hooktests.txt`) |
| `r8/gk8.py` | X-01 variants A1, A2, A4, A5 BLOCKED; A3 OPEN (correct); C1 BLOCKED; C2/C3 OPEN (Y-01); C4 control BLOCKED; S1/S2 secret scan missed (Y-03); S3 control caught |
| `r8/gk8b.py` | S5 NUL file missed (Y-03); S6 `src/Auth` security not applicable (Y-04) |
| `r8/gk8c.py`, `r8/gk8d.py` | X-02 fully reported; `.Claude/` case variant → all seven OPEN (Y-01) |
| `r8/gk8e.py` | symlinked skill → all seven OPEN (Y-02) |
| `r8/prov8.py` | provenance detects tampering of quoted names (3/3) |
| `r8/hk8.sh /tmp/r8-hk` | HK-02 cases 0–16 as expected |
