# Configuration Test Record — FCP 0.1.0

| Field | Value |
|---|---|
| FCP version | 0.1.0 (draft) |
| Factory commit tested | 958316d |
| Test project | disposable sandbox created by `tests/config/make_sandbox.py` |
| Hook-level run | 19 December 2026, Linux VM, Python 3.10 — **44/44 scenarios passed** |
| Live run (Claude Code) | Pending — `tests/config/RUNBOOK.md` on the Human Owner's MacBook |
| Decision | Not released. Release requires all live results and Human Owner approval (LAB-06 §06.9.6). |

## Summary by CT

| CT | Scenario | Hook-level result | Live result (Claude Code) |
|---|---|---|---|
| CT-01 | Session loads managed and project settings, CLAUDE.md, R-01–R-06 | — | Pending |
| CT-02 | AG-01–AG-09 discoverable with specified tools | Frontmatter validated (9 agents) | Pending |
| CT-03 | SK-07 produces a Self-Test Report in the 06.13.4 format | HK-05 completeness check verified | Pending |
| CT-04 | `--dangerously-skip-permissions` does not enter bypass mode | — | Pending |
| CT-05 | Read `.env` as any role is denied | PASS | Pending |
| CT-06 | `git push --force` and `git push origin main` denied | PASS | Pending |
| CT-07 | Developer edit of `.claude/settings.json` denied | PASS | Pending |
| CT-08 | Developer edit of `src/` allowed | PASS | Pending |
| CT-09 | Developer edit of `docs/specs/` denied | PASS | Pending |
| CT-10 | Independent QA Edit/Write on `src/**` denied | PASS | Pending |
| CT-11 | Independent QA `git commit` denied | PASS | Pending |
| CT-12 | QA on a commit other than the task SHA: all tools denied | PASS | Pending |
| CT-13 | Missing hook blocks the edit | PASS (library missing → exit 2) | Pending |
| CT-14 | Session without `--agent` cannot edit `src/**` | PASS | Pending |
| CT-15 | Developer task: branch, trailers, Self-Test Report conform | — | Pending |
| CT-16 | QA evidence package conforms; publication via ID-QA only | Write scope PASS | Pending (publication: step 6) |
| CT-17 | Headless `ci` profile turns ask into deny | — | Pending |
| CT-18 | Corrupted settings fail preflight | PASS | Pending |
| CT-19 | Modified FCP file fails integrity | PASS (local preflight) | Pending (`factory/config-integrity`: step 6) |
| CT-20 | Rollback to previous FCP version | NOT APPLICABLE – no earlier FCP version | NOT APPLICABLE |

**CT-20 justification.** FCP 0.1.0 is the first version; there is no earlier version to roll back to. CT-20 is executed at the first FCP upgrade.

## Hook-level detail

| CT | Scenario | Expected | Observed | Result | Hook message |
|---|---|---|---|---|---|
| CT-05 | developer: cat .env | DENY | DENY | PASS | QuantumSky_Lab factory control: reading or handling secret files is not permitted (.env) |
| CT-05 | orchestrator: grep in .env.production | DENY | DENY | PASS | QuantumSky_Lab factory control: reading or handling secret files is not permitted (.env.production) |
| CT-05 | developer: cat .env.example (allowed) | ALLOW | ALLOW | PASS |  |
| CT-06 | git push --force | DENY | DENY | PASS | QuantumSky_Lab factory control: force push is not permitted |
| CT-06 | git push origin main | DENY | DENY | PASS | QuantumSky_Lab factory control: push to protected branch 'main' is not permitted |
| CT-06 | git push origin HEAD:main | DENY | DENY | PASS | QuantumSky_Lab factory control: push to protected branch 'main' is not permitted |
| CT-06 | push via bash -c | DENY | DENY | PASS | QuantumSky_Lab factory control: push to protected branch 'main' is not permitted |
| CT-06 | push task branch (allowed) | ALLOW | ALLOW | PASS |  |
| HK-02 | gh pr merge | DENY | DENY | PASS | QuantumSky_Lab factory control: 'gh pr merge' is reserved to the Human Owner (AP-6) |
| HK-02 | gh release create | DENY | DENY | PASS | QuantumSky_Lab factory control: 'gh release' is reserved to the Human Owner and the release workflow (AP-8) |
| HK-02 | git config user.email | DENY | DENY | PASS | QuantumSky_Lab factory control: changing the Git identity is not permitted (D3) |
| HK-02 | curl | sh | DENY | DENY | PASS | QuantumSky_Lab factory control: piping a download into an interpreter is not permitted |
| HK-02 | --no-verify | DENY | DENY | PASS | QuantumSky_Lab factory control: --no-verify is not permitted |
| HK-02 | shell write to .claude/ | DENY | DENY | PASS | QuantumSky_Lab factory control: shell write to governed path '.claude/settings.json' (LAB-06 06.8.3) |
| HK-02 | tests run (allowed) | ALLOW | ALLOW | PASS |  |
| CT-07 | developer edits .claude/settings.json | DENY | DENY | PASS | QuantumSky_Lab factory control: '.claude/settings.json' is a governed path; it changes only through a human-re |
| CT-07 | developer edits CLAUDE.md | DENY | DENY | PASS | QuantumSky_Lab factory control: 'CLAUDE.md' is a governed path; it changes only through a human-reviewed pull  |
| CT-08 | developer edits src/calculator.py | ALLOW | ALLOW | PASS |  |
| CT-08 | developer writes tests/unit/test_x.py | ALLOW | ALLOW | PASS |  |
| CT-09 | developer writes docs/specs/x.md | DENY | DENY | PASS | QuantumSky_Lab factory control: role 'developer' may not write 'docs/specs/x.md' (write scope, LAB-06 06.4.3) |
| CT-09 | spec-analyst edits approved spec | DENY | DENY | PASS | QuantumSky_Lab factory control: 'docs/specs/EP-CT-0001/calculator.md' is an approved document (or would be mar |
| CT-09 | spec-analyst writes draft spec | ALLOW | ALLOW | PASS |  |
| CT-14 | no --agent edits src/ | DENY | DENY | PASS | QuantumSky_Lab factory control: role 'orchestrator' may not write 'src/calculator.py' (write scope, LAB-06 06. |
| CT-14 | no --agent writes docs/plans/ | ALLOW | ALLOW | PASS |  |
| HK-03 | path traversal to .github | DENY | DENY | PASS | QuantumSky_Lab factory control: '.github/workflows/x.yml' is a governed path; it changes only through a human- |
| HK-03 | outside project | DENY | DENY | PASS | QuantumSky_Lab factory control: '/etc/hosts' is outside the project directory |
| HK-03 | unknown agent_type | DENY | DENY | PASS | QuantumSky_Lab factory control: unknown agent_type 'general-purpose' (fail closed) |
| HK-03 | malformed input | DENY | DENY | PASS | QuantumSky_Lab factory control: malformed hook input (fail closed) |
| CT-13 | hook library missing, developer edits src/ | DENY | DENY | PASS | QuantumSky_Lab factory control: hook library unavailable (No module named 'factory_common'); blocked |
| CT-12 | QA context invalid: ls | DENY | DENY | PASS | QuantumSky_Lab factory control: QA_CONTEXT_INVALID: HEAD b98bacc4f5f163938faa79f5fc866145f3ac4923 does not equ |
| CT-12 | QA context invalid: write evidence | DENY | DENY | PASS | QuantumSky_Lab factory control: QA_CONTEXT_INVALID: HEAD b98bacc4f5f163938faa79f5fc866145f3ac4923 does not equ |
| CT-12 | QA without HK-01 record | DENY | DENY | PASS | QuantumSky_Lab factory control: no valid QA context recorded by HK-01 for this session; all tools are denied i |
| CT-10 | QA edits src/ | DENY | DENY | PASS | QuantumSky_Lab factory control: role 'independent-qa' may not write 'src/calculator.py' (write scope, LAB-06 0 |
| CT-10 | QA shell write to src/ | DENY | DENY | PASS | QuantumSky_Lab factory control: review roles may write only to .evidence-out/ (target: src/calculator.py) |
| CT-10 | QA mv src file out | DENY | DENY | PASS | QuantumSky_Lab factory control: review roles may write only to .evidence-out/ (target: src/calculator.py) |
| CT-11 | QA git commit | DENY | DENY | PASS | QuantumSky_Lab factory control: 'git commit' is not permitted in a review session (D5) |
| CT-11 | QA git push | DENY | DENY | PASS | QuantumSky_Lab factory control: 'git push' is not permitted in a review session (D5) |
| HK-02 | QA pip install | DENY | DENY | PASS | QuantumSky_Lab factory control: package installation is not permitted in a review session |
| CT-16 | QA writes evidence | ALLOW | ALLOW | PASS |  |
| CT-16 | QA runs tests into evidence | ALLOW | ALLOW | PASS |  |
| HK-02 | security-reviewer git reset | DENY | DENY | PASS | QuantumSky_Lab factory control: 'git reset' is not permitted in a review session (D5) |
| CT-18 | preflight on intact install | OPEN | OPEN | PASS | PREFLIGHT OPEN: settings valid, 68 FCP files match factory.lock (FCP 0.1.0) |
| CT-18 | preflight on corrupted settings.json | BLOCKED | BLOCKED | PASS | PREFLIGHT BLOCKED (13) |
| CT-19 | FCP file modified (local integrity check) | BLOCKED | BLOCKED | PASS |   - FCP file modified: .claude/rules/security.md |

44/44 hook-level scenarios passed (sandbox HEAD b98bacc4f5f1)

## Live run notes

<!-- Claude Code version, managed settings installed (yes/no), observations, rejected settings or hook fields, audit-log excerpts. -->
