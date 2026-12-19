# Configuration Tests

Scenarios CT-01 … CT-20 (LAB-06 §06.9.3) that verify the FCP: settings loading, agents, permissions, hooks, profiles, and integrity.

| File | Purpose |
|---|---|
| `make_sandbox.py` | Creates a disposable project with the FCP installed (stand-in for `factory-sync bootstrap` until step 5) |
| `preflight.py` | Claude preflight: settings validity, hook scripts, `factory.lock` integrity, CLAUDE.md import (CT-18, local CT-19) |
| `run_hook_tests.py` | Hook-level suite: feeds Claude Code hook input to the installed hooks (CT-05 … CT-14, CT-16 write scope, CT-18, CT-19) |
| `RUNBOOK.md` | Live tests with real Claude Code sessions (all CTs) |

Quick run:

```bash
python3 tests/config/make_sandbox.py ~/Projects/qts-ct-sandbox
python3 tests/config/preflight.py ~/Projects/qts-ct-sandbox
python3 tests/config/run_hook_tests.py ~/Projects/qts-ct-sandbox
```

Results are recorded in `docs/validation/CT-FCP-<version>.md`. The FCP is released only when every CT passes (or CT-20 is justified NOT APPLICABLE for the first version) and the Human Owner approves (LAB-06 §06.9.6).
