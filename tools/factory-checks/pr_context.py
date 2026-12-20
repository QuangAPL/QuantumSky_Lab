#!/usr/bin/env python3
"""Build the gatekeeper's pr.json from a GitHub pull_request event and the GitHub API (LAB-07 07.5.2).

Usage (in a gatekeeper job, with GH_TOKEN set to a read-only token):
  python3 tools/factory-checks/pr_context.py --event "$GITHUB_EVENT_PATH" --repo OWNER/REPO --out pr.json

Linking convention (PR template, A-03): the PR body contains the lines
  EP: #<issue number>
  Task: #<issue number>
The EP issue title starts with [EP-...-NNNN]; the task issue title with [EP-...-NNNN][TASK-NNNN].
EP authorization = the actor who most recently applied the label `ep-authorized` to the EP issue
(read from the issue events, not from the label list). Task state = its `state:<STATE>` label.
Reviews (ADR-0004 §2) = every submitted review as {user, state, commit_id}, in submission order.
Anything missing is left out, and the gatekeeper reports it as MISSING (BLOCKED).
"""
import argparse
import json
import re
import subprocess
import sys

EP_TITLE = re.compile(r"^\[(EP-[A-Z0-9]+(?:-[A-Z0-9]+)*-[0-9]{4})\]")
TASK_TITLE = re.compile(r"^\[(EP-[A-Z0-9]+(?:-[A-Z0-9]+)*-[0-9]{4})\]\[(TASK-[0-9]{4})\]")
LINK = re.compile(r"^\s*[-*]?\s*(EP|Task)\s*:\s*#(\d+)\s*$", re.I | re.M)


def gh_api(path, paginate=False):
    args = ["gh", "api", "-H", "Accept: application/vnd.github+json", path]
    if paginate:
        args[2:2] = ["--paginate", "--slurp"]
    p = subprocess.run(args, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError("gh api %s failed: %s" % (path, p.stderr.strip()[:200]))
    data = json.loads(p.stdout)
    if paginate and isinstance(data, list) and all(isinstance(x, list) for x in data):
        data = [item for page in data for item in page]
    return data


def build(event, repo, api=gh_api):  # api(path, paginate=False)
    pr = event["pull_request"]
    ctx = {
        "number": pr["number"], "title": pr.get("title") or "", "body": pr.get("body") or "",
        "author": (pr.get("user") or {}).get("login"), "base_ref": pr["base"]["ref"],
        "head_ref": pr["head"]["ref"], "head_sha": pr["head"]["sha"],
        "labels": [l["name"] for l in pr.get("labels") or []],
    }
    ctx["reviews"] = [{"user": (rv.get("user") or {}).get("login"), "state": rv.get("state"),
                       "commit_id": rv.get("commit_id")}
                      for rv in api("repos/%s/pulls/%d/reviews" % (repo, pr["number"]), paginate=True)]
    links = {k.lower(): int(n) for k, n in LINK.findall(ctx["body"])}
    if "ep" in links:
        issue = api("repos/%s/issues/%d" % (repo, links["ep"]))
        m = EP_TITLE.match(issue.get("title") or "")
        ep = {"issue": links["ep"]}
        if m:
            ep["id"] = m.group(1)
        actor = None
        for e in api("repos/%s/issues/%d/events" % (repo, links["ep"]), paginate=True):
            if (e.get("label") or {}).get("name") != "ep-authorized":
                continue
            if e.get("event") == "labeled":
                actor = (e.get("actor") or {}).get("login")
            elif e.get("event") == "unlabeled":
                actor = None
        if actor and "ep-authorized" in [l["name"] for l in issue.get("labels") or []]:
            ep["authorized_label_actor"] = actor
        ctx["ep"] = ep
    if "task" in links:
        issue = api("repos/%s/issues/%d" % (repo, links["task"]))
        m = TASK_TITLE.match(issue.get("title") or "")
        task = {"issue": links["task"]}
        if m:
            task["ep_id"], task["id"] = m.group(1), m.group(2)
        states = [l["name"][6:] for l in issue.get("labels") or [] if l["name"].startswith("state:")]
        if len(states) == 1:
            task["state"] = states[0]
        elif states:
            task["state"] = "AMBIGUOUS(%s)" % ",".join(states)
        if issue.get("state") == "closed":
            task["state"] = "CLOSED"
        ctx["task"] = task
    return ctx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--event", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    with open(a.event, encoding="utf-8") as fh:
        event = json.load(fh)
    if "pull_request" not in event:
        sys.exit("event has no pull_request")
    try:
        ctx = build(event, a.repo)
    except Exception as exc:  # the gatekeeper turns missing context into BLOCKED
        ctx = {"error": str(exc)}
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(ctx, fh, indent=2)
    print(json.dumps({k: v for k, v in ctx.items() if k != "body"}, indent=2))


if __name__ == "__main__":
    main()
