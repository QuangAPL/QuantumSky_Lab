# GitHub Setup — Factory Identities and Repository Controls

Roadmap step 6. Performed once by the Human Owner (ID-HUMAN). It implements LAB-07 §07.3 (identities), §07.4 (rulesets, CODEOWNERS) and §07.6 (gatekeeper) on the personal account `QuangAPL` under ADR-0001.

Status of each part:

| Part | Artifact in this repository | Status |
|---|---|---|
| Factory identities (GitHub Apps) | this guide, `tools/factory-checks/policy.json` | Human Owner action |
| Rulesets R-MAIN, R-SRC, R-EVID, R-EVID-LOCK, R-TAG | `tools/github/rulesets/`, `tools/github/apply_rulesets.py` | Ready |
| Gatekeeper workflow (7 required checks) | `factory-config/github/workflows/factory-gatekeeper.yml` (FCP 0.2.0) | Ready (actionlint); live test on the pilot |
| QA / Security Review in CI with ID-QA publication | `factory-config/github/workflows/factory-qa.yml` (FCP 0.2.0) | Ready (actionlint); live test on the pilot |
| Container image build, Trivy scan, Syft SBOM | gatekeeper `security-scan` job, `scan_security.py` 0.2 | Ready; checksums verified at run time |
| factory-sync workflow (FCP PRs as ID-SYNC) | `.github/workflows/factory-sync.yml` (factory repository) | Ready (actionlint) |
| Factory repository CI | `.github/workflows/factory-ci.yml` | Ready |

## 1. Push the factory repository

```bash
cd ~/Projects/QuantumSky_Lab
git push origin main
```

On GitHub, **Settings → General → Danger Zone → Change visibility → Public** (ADR-0001), if not done yet. Then **Settings → Code security**: enable *Secret scanning* and *Push protection*, and *Dependabot alerts*.

## 2. Create the three GitHub Apps

GitHub → your avatar → **Settings → Developer settings → GitHub Apps → New GitHub App**. Create one App per identity. App names are global on GitHub; if a name is taken, add a suffix (for example `qtslab-dev`) and use the real name in step 3.

Common settings for all three:

- Homepage URL: `https://github.com/QuangAPL/QuantumSky_Lab`
- Webhook: **untick Active** (no webhook)
- Where can this App be installed: **Only on this account**

Repository permissions (everything not listed stays *No access*):

| Permission | ID-DEV `labfactory-dev` | ID-QA `labfactory-qa` | ID-SYNC `labfactory-sync` |
|---|---|---|---|
| Contents | Read and write | Read and write | Read and write |
| Pull requests | Read and write | Read and write | Read and write |
| Issues | Read and write | Read and write | Read-only |
| Workflows | **No access** | **No access** | Read and write |
| Checks, Commit statuses | **No access** | **No access** | **No access** |
| Actions, Administration, Environments, Deployments | **No access** | **No access** | **No access** |
| Metadata | Read-only (automatic) | Read-only | Read-only |

After creating each App:

1. Note its **App ID** (on the App's General page).
2. **Generate a private key** and store the downloaded `.pem` file outside every repository (for example in your password manager). Never commit it.
3. **Install App → Only select repositories**. Install ID-SYNC first on a project; ID-QA and ID-DEV are installed during onboarding (LAB-09 B6, B7), not on the factory repository.

## 3. Record the identities in the policy

Edit `tools/factory-checks/policy.json` (through a pull request or a reviewed commit):

```json
"dev_identity":  {"name": "labfactory-dev[bot]",  "email_suffix": "+labfactory-dev[bot]@users.noreply.github.com",  "app_id": 1234567},
"qa_identity":   {"name": "labfactory-qa[bot]",   "email_suffix": "+labfactory-qa[bot]@users.noreply.github.com",   "app_id": 1234568},
"sync_identity": {"name": "labfactory-sync[bot]", "email_suffix": "+labfactory-sync[bot]@users.noreply.github.com", "app_id": 1234569},
"sync_login": "labfactory-sync[bot]"
```

The bot name is the App name plus `[bot]`. The gatekeeper accepts QA evidence only from the QA bot.

## 4. Store the App credentials as secrets

Only workflows that need an identity receive its key (LAB-07 §07.3.6). In each project repository that uses QA publication: **Settings → Secrets and variables → Actions → New repository secret**:

- `QA_APP_ID`, `QA_APP_PRIVATE_KEY` (ID-QA)
- `ANTHROPIC_API_KEY` — a **dedicated** key used only for factory QA, with a monthly spend limit set in the Claude Console, rotated on a schedule and after any suspected exposure (LAB-07 §07.7.2). The assessment job runs candidate code next to this key; never reuse a personal or production key.

In the factory repository (for the factory-sync workflow, step 6B):

- `SYNC_APP_ID`, `SYNC_APP_PRIVATE_KEY` (ID-SYNC)

ID-DEV credentials are used by agent sessions on the factory machine (step 8), never by CI jobs that run pull-request code.

## 5. Protect a project repository

Rulesets are applied per project during onboarding (LAB-09 B4–B6), not to the factory repository:

```bash
gh auth login
python3 tools/github/apply_rulesets.py --repo QuangAPL/<project> --dry-run      # review
python3 tools/github/apply_rulesets.py --repo QuangAPL/<project> --only R-SRC,R-EVID,R-EVID-LOCK,R-TAG
# after the seven checks have completed once on the onboarding verification PR:
python3 tools/github/apply_rulesets.py --repo QuangAPL/<project> --only R-MAIN
```

R-MAIN requires the seven `factory/*` checks with GitHub Actions (integration ID 15368) as the expected source, a code-owner review, dismissal of stale approvals, and an up-to-date branch, with no bypass actors. R-EVID lets only ID-QA write `factory/evidence`; R-EVID-LOCK forbids deletion and force pushes for everyone.

## 6. Run Independent QA and Security Review

When `factory/pr-hygiene`, `factory/self-test`, `factory/ci` and `factory/config-integrity` are green on a pull request: **Actions → factory-qa → Run workflow**, enter the PR number and the role (`independent-qa`, then `security-reviewer` if the change is security-relevant). The workflow checks the prerequisites, assesses the exact head SHA in a fresh clone, publishes the evidence to `factory/evidence` as ID-QA, and re-runs the gatekeeper so that `factory/qa-decision` and `factory/security` are recomputed.

## 7. Distribute the FCP to a project

In the factory repository: **Actions → factory-sync → Run workflow** with the project name, `adopt` or `upgrade`, and the factory commit that released the FCP. ID-SYNC opens the pull request; you run `factory-sync verify`, approve, and merge (ADR-0003).

## 8. Verify (GH-00)

On the first project (the pilot, roadmap step 8), confirm and record in `docs/validation/`:

- Rulesets accept the three Apps as bypass actors on a personally owned repository (ADR-0001 condition 5).
- A status named `factory/ci` posted by any source other than GitHub Actions does not satisfy R-MAIN (CIT-14).
- The Human Owner can approve and merge a PR authored by ID-DEV; ID-DEV cannot push `main` or `factory/evidence`.
- The Trivy and Syft release assets and checksum file names match the workflow (versions 0.77.0 and 1.58.0).
- Headless Claude Code in CI honours the managed settings at `/etc/claude-code/managed-settings.json`, the review profile, and the hooks (repeat CT-10, CT-11, CT-12 in CI).

**Before releasing FCP 0.2.0:** fill in `policy.json` with the real App names, email suffixes, and App IDs. The gatekeeper and the publisher read the policy from the factory commit that released the FCP, so identities become part of the release.
