#!/usr/bin/env bash
# Start a Claude Code session in a project that acts on GitHub as a factory identity (LAB-07 07.3, D3).
#
#   tools/github/agent_session.sh <project-dir> <role-id> <path-to-app-key.pem>
#
# developer, test-engineer, spec-analyst, ... act as ID-DEV (labfactory-dev[bot]).
# The token lives only in this session's environment (GH_TOKEN, 1 hour); git uses it through
# `gh auth git-credential`. Commits are authored by the bot. Run this as the Human Owner;
# agents cannot change Git identity themselves (HK-02).
set -euo pipefail
project=$(cd "$1" && pwd); role=$2; key=$3
factory=$(cd "$(dirname "$0")/../.." && pwd)
case "$role" in
  independent-qa|security-reviewer) echo "Review roles run in CI (factory-qa workflow) or in a separate clone; not here." >&2; exit 1 ;;
esac
remote=$(git -C "$project" remote get-url origin)
repo=$(echo "$remote" | sed -E 's#^https://github.com/##; s#^git@github.com:##; s#\.git$##')
name=$(python3 -c "import json;print(json.load(open('$factory/tools/factory-checks/policy.json'))['dev_identity']['name'])")
token=$(python3 "$factory/tools/github/app_token.py" --identity dev --key "$key" --repo "$repo")
bot_id=$(GH_TOKEN="$token" gh api "users/${name/\[bot\]/%5Bbot%5D}" --jq .id)
git -C "$project" config user.name "$name"
git -C "$project" config user.email "${bot_id}+${name}@users.noreply.github.com"
git -C "$project" config --replace-all credential.https://github.com.helper ""  # re-runnable (F-06)
git -C "$project" config --add credential.https://github.com.helper "!gh auth git-credential"
echo "Session as $name for $repo (token valid 1 hour). Role: $role"
cd "$project"
GH_TOKEN="$token" exec claude --agent "$role"
