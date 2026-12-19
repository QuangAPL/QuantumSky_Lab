# Factory Configuration Package (FCP) — Source

Source of the FCP defined in LAB-06 and distributed to project repositories by `tools/factory-sync` (pinned in each project by `factory.lock`).

Planned layout (built in roadmap step 3, FCP v0.1):

```text
factory-config/
├── CLAUDE.factory.md          Factory section imported by each project's CLAUDE.md
├── .claude/
│   ├── settings.json          Baseline shared settings (LAB-06 06.6.4)
│   ├── rules/                 R-01 … R-09
│   ├── agents/                AG-01 … AG-09
│   ├── skills/                SK-01 … SK-16
│   ├── hooks/                 HK scripts
│   └── profiles/              development / review / release / ci
├── managed/managed-settings.json
└── github/                    Templates for LAB-07 (PR template, CODEOWNERS, issue forms)
```

Nothing in this folder configures work on the factory repository itself; that is the root `CLAUDE.md` and `.claude/`.
