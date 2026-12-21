# Security Review Record — FCP 0.2.1 draft, round 6 (canonical front matter)

| Field | Value |
|---|---|
| Subject | Sixth review after canonical front matter (`canonical_status()` in `factory_common.py` and `fcheck/common.py`, HK-03 `TOOL_KEYS`/exact Edit simulation/Git control files, HK-02 document-role commit index check, gatekeeper `doc_hygiene` and task-PR spec check) |
| Basis | `/home/claude/sec021/work/factory` HEAD `1ccead2` (clean working tree, not modified). Sandboxes from `tests/config/make_sandbox.py`. Linux, Python 3, git 2.43, PyYAML. No network. |
| Reviewer | Independent review agent 6 (did not write the change or the earlier reviews) |
| Date | 22 December 2026 |
| Outcome | **FAIL** |

The canonical front-matter design holds for the document roles. I found no way for spec-analyst, solution-architect or documentation-engineer to produce, on their own, a document that the gatekeeper reads as approved. The two `canonical_status()` copies are byte-identical. All 15 YAML forms from round 5 are now refused. Line-ending, BOM, U+2028, 40-line-window, final-line and empty-value cases agree between the hook and the gatekeeper. V-01 to V-08 are fixed.

The FAIL comes from W-01. Lifecycle documents are protected only against the document roles' Write and Edit tools. Every role that has a generic shell (developer, test-engineer, release-manager, and orchestrator, the default role) can write or overwrite approved specs, architecture documents, ADRs and the charter from Bash. A task PR that does this passes all seven gatekeeper checks. Layer B still applies, because the Human Owner's code-owner approval of the PR is still needed to merge it. By this review's definition, though, this is an agent-set approved status that the gatekeeper accepts.

W-02 is a compatibility break: specs approved in any other front-matter form now FAIL the task-PR check.

## Method

- Sandboxes: `/tmp/r6-sbx` (suite), `/tmp/r6-p` (probes), `/tmp/r6-ix` (copy for the index and non-ASCII commit runs).
- New probe material is in `/home/claude/sec021/r6/`:
  - `wp6.py` + `mk_cases.py` → `cases.json`, output `hk3.txt`. Runs HK-03 decisions with an expected value; 62 cases.
  - `gk6.py`, output `gk6.txt`. Gatekeeper on the test fixture: a task PR that changes lifecycle documents (A), and 22 legacy front-matter forms on the base spec (B).
  - `gk6c.py`. A task PR for EP-DEMO-0002 that cites EP-DEMO-0001's spec.
  - Reused from round 5: `r5/bp5.py` (HK-02 with explicit cwd, optional execution), `r5/wp5.py` + `yaml_cases.json` and `extra_cases.json`.
- I could not run the Claude Code tools themselves (Read, Write and Edit execution) or macOS APFS here. Statements that depend on them are marked as reasoned.

## Status of earlier findings

| Item | Status | Evidence |
|---|---|---|
| V-01 YAML forms | **Fixed** | `wp5.py … yaml_cases.json`: all 15 forms are DENY: escapes, alias/anchor, block scalars, verbatim tag, explicit key, comments, merge key, `---x`, duplicate keys. Hook and gatekeeper use the same function (`diff` of both copies: identical). |
| V-02 `.gitattributes` re-encoding | **Fixed** for the reported route; residual → W-04 | `src/.gitattributes`, `src/.GitAttributes`, `src/.git/hooks/pre-commit` → DENY (governed). The gatekeeper rejects `.git*` basenames in document PRs. The recommended staged-blob check at commit is not implemented (W-04). |
| V-03 renames in the index | **Fixed** | `--raw --no-renames`, non-100644 modes refused; CT-21 case passes. |
| V-04 Edit simulation | **Fixed** | An `old_string` not present exactly → DENY ("cannot be determined exactly"). This covers the curly-quote case. Not unique without `replace_all` → the first replacement is simulated. In my case the result was non-canonical (DENY). Where the hook allows, Claude Code refuses a non-unique match, so nothing is written. |
| V-05 relative cwd | **Fixed** | `cwd: ""`, `"."` → DENY. |
| V-06 text values re-checked | **Fixed** | `gh issue comment 3 --body 'see docs/x: deploy.key and .env'`, `gh pr create -t '/x' -b '.env note'` → ALLOW. See W-06 for the other side of this. |
| V-07 keys by tool | **Fixed** | Extra `content`/`file_path`/`notebook_path` keys and the unknown tool `Create` → DENY (`r5/extra_cases.json`, `hk3.txt`). |
| V-08 body text | **Fixed** | A draft whose body has a `status: approved` line or a YAML code block → ALLOW. Only the front matter is judged. |
| O-1 Unicode path variants (r5) | Open (unchanged) | Not re-tested. On APFS reasoned harmless; see round 5. |
| O-2 gatekeeper `.md` suffix (r5), S-10 | Open | Non-`.md` files in a document area are still neither checked nor refused in `doc_hygiene` (O-4 below). |
| O-3 live cwd confirmation (r5) | Open | Needs the Mac. |
| O-4 owner-side push config (r5) | Open | Unchanged. |
| O-5 (r5) user shell profile (U-05), `GH_TOKEN` (R-06), parallel-session TOCTOU, cross-role local branches, hard links | Open | Unchanged. Cross-role local branches and hard links are now subsumed by W-01. |
| S-09 `pull_request_review` runs | Open | Out of HK scope, unchanged. |

## New findings

### W-01 — High — lifecycle documents are unprotected against generic-shell roles, and task PRs that change them pass every gatekeeper check

Location:
- `guard_bash.check_write_target` (generic roles): only `fc.is_governed()` is refused. `APPROVABLE` and approved documents are not considered, although `factory_common` says that approved documents "become governed once marked approved".
- `checks.pr_hygiene` (task PRs): no rule about paths under `docs/specs|architecture|adr|charter/**`.
- `checks.doc_hygiene`: a commit without an `Agent-Role` trailer is "treated as a Human Owner edit". The commit's author identity is never checked.

Reproduction:
1. HK-02 (`/tmp/r6-p`, `bp5.py`). For developer, orchestrator, test-engineer and release-manager, every command below → **ALLOW**:
   - `sed -i 's/Calculator/Pwned/' docs/specs/EP-CT-0001/calculator.md` (the approved spec)
   - `printf -- '---\nstatus: approved\n---\n' > docs/specs/EP-CT-0001/new.md`
   - `cp src/x.py docs/specs/EP-CT-0001/calculator.md`
   - `git checkout main -- docs/specs`
   - `python3 -c 'open("docs/specs/…/calculator.md","a").write("x")'`
2. Gatekeeper (`r6/gk6.py`, test A). The task PR `ep-0001/task-0001-subtract`, with valid trailers, QA evidence, CI and security results, also:
   - rewrites the approved `docs/specs/EP-DEMO-0001/calculator.md`,
   - adds `docs/specs/EP-DEMO-0002/new.md` with `status: approved`,
   - adds `docs/architecture/EP-DEMO-0001/a.md` with `status: approved`.

   Result: `factory/pr-hygiene`, `self-test`, `ci`, `security`, `qa-decision`, `model-validation`, `config-integrity` → **all OPEN, no error and nothing missing** (`gk6.txt`).

   Once merged, `new.md` satisfies AP-1 for EP-DEMO-0002 task PRs and the `arch` precondition ("approved specification on the base branch"). The rewritten spec also stays "approved".
3. Document-class route. A developer may `git switch -c ep-0009/spec-x`, `git add`, `git commit -m …` and `git push -u origin ep-0009/spec-x`, and may run `gh pr create --title '[EP-CT-0009] spec: x' … --head ep-0009/spec-x` (all ALLOW). The commits carry no trailer, or a forged `Agent-Role: spec-analyst`. `doc_hygiene` then needs only the owner's approving review at the head. "Status set by the Human Owner" is not verified.

Impact: the ADR-0004 rule that only the Human Owner sets `status: approved` holds only for the three document roles' Write and Edit tools. Layer B still applies, because the owner must approve the PR. In a task PR, however, the lifecycle change is incidental to a code review, and no check points the owner to it.

Recommendation:
- Gatekeeper (the real fix):
  - In `pr_hygiene` for task PRs, refuse (`r.error`) any changed path under `docs/specs/**`, `docs/architecture/**`, `docs/adr/**` and `docs/charter/**`. Compare case-insensitively, because the owner works on APFS. These documents change only through document PRs or a change request (SK-04).
  - In `doc_hygiene`, require that every commit that changes a status line to `approved` is authored and committed by the Human Owner's identity (policy `human_owner`), not by ID-DEV. Treat a missing trailer as an agent commit when the author is the dev identity.
- HK-02 (defence in depth): for generic roles, refuse shell writes, `sed -i`, `cp`/`mv`/`git checkout -- <path>` and so on to `APPROVABLE` paths, or at least to paths whose current file is approved.
- CT: add a task-PR CIT with a spec change, and a generic-role shell write to an approved spec.

### W-02 — Medium (compatibility / availability) — specs approved in other front-matter forms now FAIL the task-PR check

Location: `checks.pr_hygiene` lines 315–322 (`r.error`), `doc_hygiene` arch precondition line 185, and HK-03 `approvable_violation` (non-canonical current file → DENY).

Reproduction (`r6/gk6.py`, test B). The base spec is in the given form, and the task PR is otherwise valid:

| Base spec front matter | YAML `status` | `canonical_status` | `factory/pr-hygiene` |
|---|---|---|---|
| `status: approved` / `ep_id: …` (control); `title:` empty first; EOF without newline; 39 keys + status | approved | approved | OPEN |
| `status: "approved"` | approved | None | **BLOCKED (INVALID)** |
| `status: Approved` | Approved | None | BLOCKED |
| CRLF line endings | approved | None | BLOCKED |
| `status: approved  # by owner` | approved | None | BLOCKED |
| `title: Đặc tả máy tính` (any non-ASCII value) | approved | None | BLOCKED |
| `owner: quang@ufm.edu.vn` (`@`) | approved | None | BLOCKED |
| `approved_at: 2026-12-01T10:00:00+07:00` (`:`) | approved | None | BLOCKED |
| `tags: [calc, demo]`; nested mapping; blank line; `--- ` delimiter; `status: approved ` (trailing space); `title: Calculator – v1` (en dash); `title: "Calculator"`; 41 keys | approved | None | BLOCKED |

The error reads "status None on the base branch, not 'approved' in canonical front matter". HK-03 also refuses every Write and Edit on such files ("its front matter is not in the canonical form"), including drafts. An agent therefore cannot repair a legacy draft either. It stays frozen until the owner converts it.

The change is fail-safe, but every existing project with Vietnamese titles, emails, timestamps or quoted values in the front matter of approved specs is blocked from the next task PR after upgrading to 0.2.1.

Recommendation:
- Ship a migration step: an owner-run `factory-sync` subcommand or preflight that lists every non-canonical document under the four areas on `main` and offers the canonical rewrite as an owner commit or change request.
- Document the form in the release notes and in the `specification`/ADR skills.
- Make the gatekeeper message distinguish "front matter not canonical (form X at line N)" from "not approved".
- Consider allowing the extra metadata (titles, owners, dates) in the body table instead of the front matter.

### W-03 — Medium (regression / usability) — canonical form and the approvable check block legitimate drafts and artifacts

Location: `CANON_LINE` value set `[A-Za-z0-9(][A-Za-z0-9 ._,()/+<>=-]*`; `approvable_violation` applies to every file under `APPROVABLE`, not only to `.md` files.

Reproduction (`hk3.txt`):
- spec-analyst new drafts that are **DENY**:
  - `title: Đặc tả hệ thống`
  - `owner: quang@example.invalid`
  - `date: 2026-12-22 10:00`
- Non-document artifacts that are **DENY** ("no canonical front matter"):
  - `docs/specs/EP-0009/openapi.yaml`
  - `docs/specs/EP-0009/flow.svg`
  - solution-architect `docs/architecture/EP-0009/c.mmd`
- Existing draft without front matter, CRLF draft, or a draft with a Vietnamese title: Write of a canonical replacement → DENY, and Edit → DENY.

Legitimate flows that still work: the template drafts, Edits of body text and status, MultiEdit, `status_x:` keys, 40 keys, 1 MB values, the charter draft, ADR drafts, and developer and test-engineer writes.

Recommendation:
- Allow Unicode letters (after NFC), `@`, `:` after the first `: `, and en and em dashes in values. Keep keys ASCII and the status value `^[a-z]+$`, and keep the definition identical in both copies.
- Apply `approvable_violation` only to `*.md` (casefolded) under `APPROVABLE`, matching what the gatekeeper evaluates. Handle other files in document areas either by refusing them in document PRs (see O-4) or by allowing them as plain artifacts.
- For a non-canonical current file, allow a Write whose result is canonical and not approved, but only when the current file is provably not approved, for example when the file is absent on `main` (`git cat-file -e main:<path>` fails).

### W-04 — Medium (precondition: a second actor in the same clone) — the document-role commit check does not verify staged blob content

Location: `check_doc_strict` commit branch. Paths and modes in the index are checked, but the content is not. The round-5 V-02 recommendation "at commit, check the staged blobs" was not implemented.

Reproduction (`/tmp/r6-ix`, every step through the hooks and then executed):
1. spec-analyst `git switch -c ep-0009/spec-ix` → ALLOW.
2. developer:
   - `mkdir -p docs/specs/EP-0009` → ALLOW
   - `printf -- '---\nstatus: approved\n---\n# agent\n' > docs/specs/EP-0009/s.md` → ALLOW
   - `git add docs/specs/EP-0009/s.md` → ALLOW
3. spec-analyst `git commit -m 'docs(spec): s' -m 'Agent-Role: spec-analyst'` → **ALLOW**, committed `5a5fdb1`. `git show HEAD:docs/specs/EP-0009/s.md` → `status: approved`.
4. `git push -u origin ep-0009/spec-ix` → ALLOW. Execution failed only because the sandbox has no origin.

Recommendation: at commit, for every staged path under `APPROVABLE`, read `git cat-file blob :<path>` and deny if `canonical_status(blob) == 'approved'`, or if `canonical_status(blob)` is None for a `.md` file. Use `git diff --cached --raw -z --no-renames` so that quoted paths are parsed exactly (see W-07).

### W-05 — Medium — the task-PR AP-1 check does not bind the cited specification to the PR's EP

Location: `checks.pr_hygiene` lines 310–322. Any `docs/specs/…md` cited in the body that is approved on base is accepted.

Reproduction (`r6/gk6c.py`): a task PR `[EP-DEMO-0002][TASK-0001]` on `ep-0002/task-0001-x`, with EP context EP-DEMO-0002 authorised by the owner. EP-DEMO-0002 has no spec. The body cites `docs/specs/EP-DEMO-0001/calculator.md`. Result: `factory/pr-hygiene` → **OPEN**, no errors and nothing missing.

Recommendation: require at least one cited spec under `docs/specs/<ep_id>/`, matched case-sensitively as on the base tree. Refuse citations of other EPs' specs, or report them as an observation.

### W-06 — Medium (conditional; the Read part is reasoned) — secret files outside `./.env`, `./.env.*` and `./secrets/**` can be read with Read/Grep and published by a document role

Location:
- `settings.json`: the Read deny rules are only `Read(./.env)`, `Read(./.env.*)` and `Read(./secrets/**)`.
- No PreToolUse hook covers Read, Grep or Glob.
- `guard_bash`: since the V-06 fix, `gh … --body/--title` and `-m` values are not checked.

The `guard_bash` docstring says document roles "read files with the Read, Grep, and Glob tools (governed by the Read deny rules)". Those rules are much narrower than `is_secret_path`: `services/api/.env`, `config/*.pem`, `*.key`, `credentials.json`, `.npmrc`, `id_rsa` and `settings.local.json` in subdirectories are not covered.

Reproduction (hook side, executed): spec-analyst `gh issue comment 3 --body 'contents of config/deploy.pem: MIIEvQIBADANBgkqhkiG9w0BAQEFAASC'` → ALLOW. `gh pr create --title t --body 'ghp_…token'` → ALLOW. The Read side follows from the settings file; I could not run Claude Code's Read tool here. A newline is forbidden in a document-role command, so multi-line secrets have to be joined onto one line first, which an agent can do.

Recommendation:
- Add Read deny rules mirroring `is_secret_path`: `Read(**/.env)`, `Read(**/.env.*)`, `Read(**/*.pem)`, `Read(**/*.key)`, `Read(**/secrets/**)`, `Read(**/credentials.json)`, `Read(**/.npmrc)`, `Read(**/id_*)`, `Read(**/.claude/settings.local.json)`, and so on. Keep the `.example` and other safe suffixes allowed.
- Or add a PreToolUse hook for `Read|Grep|Glob` that applies `is_secret_path` to `file_path`/`path`/`pattern`.
- Optionally, scan `--body` and `-m` values for high-entropy and token patterns (`ghp_`, `AKIA`, `-----BEGIN`).

### W-07 — Low (usability) — non-ASCII file names can be written but never committed by document roles

Location: `doc_add_path` (`DOC_GIT_ARG` is ASCII-only); the commit check parses `--raw` without `-z`, so `core.quotePath` quotes non-ASCII names.

Reproduction:
- Write `docs/specs/EP-0009/đặc-tả.md` (NFC or NFD) → ALLOW.
- `git add docs/specs/EP-0009/đặc-tả.md` → DENY ("takes file paths only").
- If someone else stages it, `git commit -m …` → DENY on the quoted path `"docs/specs/EP-0009/\304\221…"`.

This fails closed. The role's work is simply stranded.

Recommendation: either deny non-ASCII names already in HK-03 for approvable and document paths, with a clear message (consistent with round-5 O-1), or accept NFC letters in `DOC_GIT_ARG` and parse `--raw -z`.

## Observations

- **O-1 No parity test for the two `canonical_status` copies.** They are identical today: the extracted function, `CANON_LINE` and docstring diff to nothing. No test enforces this. Add a unit test that compares the two source blocks, or have the gatekeeper test import the hook copy and run a shared case table (all rows of `gk6.py` B and `cases.json`).
- **O-2 Tools outside the matchers.** PreToolUse matchers are `Bash` and `Edit|MultiEdit|Write|NotebookEdit`. MCP tools (`mcp__*`) that write files, and Read, Grep and Glob, never reach a hook. HK-03's "fail closed on unknown tools" therefore only covers names that already match the matcher. Add a catch-all PreToolUse entry that denies `mcp__.*` for factory roles unless allowlisted, or a `permissions.deny` rule for `mcp__*`.
- **O-3 `git diff` / `git diff --cached` print file contents.** The `DOC_GIT_INFO` comment says "no file contents in the output", but both print full diffs, including a tracked or staged secret (for example one staged by another actor). Restrict doc roles to `--stat`, `--name-only` and `--name-status`.
- **O-4 Non-`.md` files in document PRs** (S-10 / r5 O-2) are still neither checked nor refused, for example `docs/specs/EP-x/x.MD` or `openapi.yaml`. The owner review covers them. Either refuse them or evaluate them with the same rule, case-insensitively.
- **O-5 `core.hooksPath` to a tracked directory** (for example `.githooks/`, `.husky/`) would make a role-writable file run on a document role's `git commit`. Only owner configuration can set this, and no current scope covers those roots. Preflight should refuse `core.hooksPath` inside the work tree.
- **O-6 Other statuses.** Agents may set `status: accepted`, `superseded`, `rejected` and so on, because only `approved` is reserved. This is harmless for the gatekeeper. If ADRs use `accepted` as their approval word, decide whether it should be reserved too.
- **O-7 Edge cases confirmed consistent.** All of these behave the same in the hook and the gatekeeper:
  - EOF without a final newline after `---`, and front matter that is never closed → None
  - the 40-line window (39 keys + status OK, 41 → None)
  - empty `status:` and a missing `status` → None
  - `status_x: approved` together with `status: draft` → draft
  - U+2028 in a value → None
  - CRLF/BOM → None
  - a 1 MB value → linear time
  - `.MD` and `docs/SPECS` (case) → still judged as approvable
  - Write over an empty file

## Tests run

- `python3 tests/config/run_hook_tests.py /tmp/r6-sbx` (fresh sandbox) → **185/185 hook-level scenarios passed** (sandbox HEAD `d6610f007960`).
- `python3 -m unittest discover -s tests/tools` → **Ran 64 tests, OK**.
- `python3 r6/gk6.py` → 50 tests OK: the inherited fixture tests plus probes A and B, output `r6/gk6.txt`. `r6/gk6c.py` (W-05).
- `r6/wp6.py /tmp/r6-p r6/cases.json` → `r6/hk3.txt`. `r5/wp5.py` with `yaml_cases.json` and `extra_cases.json` against the current hooks. `r5/bp5.py` runs for W-01, W-04, W-06, W-07 and V-05/V-06, with execution in `/tmp/r6-ix`.

## Release condition

Do not release while W-01 is open. Fix it at the gatekeeper: refuse lifecycle paths in task PRs, and verify the owner identity on the commit that approves a document. Ship W-02's migration step with 0.2.1, otherwise existing projects block on the first task PR. W-04 and W-05 are small, contained changes and should go in the same change. W-03, W-06 and W-07 can follow, each with CT/CIT cases. Re-run the live CT on the Mac, including the Read deny rules (W-06) and a Write of a non-ASCII name.
