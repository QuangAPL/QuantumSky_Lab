# factory-sync

Distributes the Factory Configuration Package (FCP) to project repositories (LAB-06 §06.2.5, LAB-09 §09.5–§09.6). It reads the FCP from a **commit** of this factory repository, never from a working tree, and refuses unreleased FCP versions.

```bash
python3 tools/factory-sync/factory_sync.py <command> ...
```

| Command | What it does | LAB-09 step |
|---|---|---|
| `bootstrap PROJECT --name NAME [--owner LOGIN] [--commit]` | Project template: README, CLAUDE.md (with the factory import), `.gitignore`, `.factory/` (applicability, ci, project-settings, size-exclusions), `docs/` tree, CODEOWNERS (`*` → Human Owner). No FCP files. | B3 |
| `adopt PROJECT [--fcp REF] [--commit]` | Installs the released FCP: factory-owned files, generated `.claude/settings.json`, `.claude/factory.lock`. With `--commit`, on branch `factory/fcp-<version>`. | B5 |
| `upgrade PROJECT [--fcp REF] [--commit]` | Moves to another released FCP; removes files the new FCP no longer owns. | 09.10 |
| `verify PROJECT` | Runs `factory/config-integrity` on the project's HEAD. | B5, PV-04 |
| `render-settings PROJECT` | Regenerates `.claude/settings.json` after a reviewed change to `.factory/project-settings.json`; rejects additions outside the LAB-09 §09.6.7 policy. | 09.6.7 |
| `publish-evidence PROJECT --run-id ID [--from .evidence-out]` | Validates QA evidence (schema, SHA binding, size, sensitive-data scan, append-only) and publishes it as one commit on `factory/evidence`, authored by the QA identity. | LAB-07 §07.7.7 |

Locally, the identities are commit metadata only. Authenticated operation as ID-SYNC (pull requests) and ID-QA (evidence) comes with the GitHub Apps in roadmap step 6.
