#!/usr/bin/env python3
"""Tests for the GitHub layer: pr_context, scan_security, workflow structure, rulesets (LAB-07)."""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), "..", ".."))
TOOLS = os.path.join(ROOT, "tools", "factory-checks")
sys.path.insert(0, TOOLS)
import yaml  # noqa: E402
import pr_context  # noqa: E402
from fcheck import checks  # noqa: E402

GATEKEEPER_WF = os.path.join(ROOT, "factory-config", "github", "workflows", "factory-gatekeeper.yml")


def event(body):
    return {"pull_request": {"number": 7, "title": "[EP-X-0001][TASK-0002] t", "body": body,
                             "user": {"login": "labfactory-dev[bot]"}, "base": {"ref": "main"},
                             "head": {"ref": "ep-0001/task-0002-x", "sha": "a" * 40},
                             "labels": [{"name": "security-review-required"}]}}


class FakeAPI:
    def __init__(self, ep_events, task_labels, ep_labels=("ep-authorized",), reviews=()):
        self.ep_events, self.task_labels, self.ep_labels = ep_events, task_labels, ep_labels
        self.reviews = list(reviews)

    def __call__(self, path, paginate=False):
        if path.endswith("/pulls/7/reviews"):
            return self.reviews
        if path.endswith("/issues/11"):
            return {"title": "[EP-X-0001] Fraud scoring", "labels": [{"name": n} for n in self.ep_labels], "state": "open"}
        if path.endswith("/issues/11/events"):
            return self.ep_events
        if path.endswith("/issues/12"):
            return {"title": "[EP-X-0001][TASK-0002] Score API", "labels": [{"name": n} for n in self.task_labels],
                    "state": "open"}
        raise AssertionError(path)


def labeled(actor, ev="labeled", name="ep-authorized"):
    return {"event": ev, "label": {"name": name}, "actor": {"login": actor}}


class PRContextTest(unittest.TestCase):
    BODY = "## References\nEP: #11\nTask: #12\n"

    def test_links_ids_actor_state(self):
        ctx = pr_context.build(event(self.BODY), "o/r", FakeAPI([labeled("QuangAPL")], ["type:task", "state:READY"]))
        self.assertEqual(ctx["ep"], {"issue": 11, "id": "EP-X-0001", "authorized_label_actor": "QuangAPL"})
        self.assertEqual(ctx["task"]["id"], "TASK-0002")
        self.assertEqual(ctx["task"]["state"], "READY")
        self.assertEqual(ctx["labels"], ["security-review-required"])

    def test_last_labeler_counts_and_unlabel_resets(self):
        api = FakeAPI([labeled("QuangAPL"), labeled("labfactory-dev[bot]")], ["state:READY"])
        self.assertEqual(pr_context.build(event(self.BODY), "o/r", api)["ep"]["authorized_label_actor"],
                         "labfactory-dev[bot]")
        api = FakeAPI([labeled("QuangAPL"), labeled("QuangAPL", "unlabeled")], ["state:READY"], ep_labels=())
        self.assertNotIn("authorized_label_actor", pr_context.build(event(self.BODY), "o/r", api)["ep"])

    def test_reviews_in_submission_order(self):
        reviews = [{"user": {"login": "QuangAPL"}, "state": "APPROVED", "commit_id": "a" * 40, "body": "ok"},
                   {"user": {"login": "QuangAPL"}, "state": "DISMISSED", "commit_id": "a" * 40}]
        ctx = pr_context.build(event("no links"), "o/r", FakeAPI([], [], reviews=reviews))
        self.assertEqual(ctx["reviews"], [{"user": "QuangAPL", "state": "APPROVED", "commit_id": "a" * 40},
                                          {"user": "QuangAPL", "state": "DISMISSED", "commit_id": "a" * 40}])

    def test_missing_links_and_ambiguous_state(self):
        ctx = pr_context.build(event("no links"), "o/r", FakeAPI([], []))
        self.assertNotIn("ep", ctx)
        api = FakeAPI([labeled("QuangAPL")], ["state:READY", "state:CLOSED"])
        self.assertTrue(pr_context.build(event(self.BODY), "o/r", api)["task"]["state"].startswith("AMBIGUOUS"))


class ScanSecurityTest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="qts-scan-")
        for c in (["init", "-q", "-b", "main"], ["config", "user.name", "t"], ["config", "user.email", "t@t"]):
            subprocess.run(["git", "-C", self.d] + c, check=True)
        open(os.path.join(self.d, "a.py"), "w").write("x = 1\n")
        subprocess.run(["git", "-C", self.d, "add", "-A"], check=True)
        subprocess.run(["git", "-C", self.d, "commit", "-qm", "i"], check=True)

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def scan(self):
        out = os.path.join(self.d, "..", os.path.basename(self.d) + "-sec.json")
        p = subprocess.run([sys.executable, os.path.join(TOOLS, "scan_security.py"), "--repo", self.d,
                            "--base", "main", "--out", out], capture_output=True, text=True)
        with open(out) as fh:
            data = json.load(fh)
        return p.returncode, data, p.stdout

    def commit(self, name, text):
        subprocess.run(["git", "-C", self.d, "switch", "-q", "-C", "pr"], check=True)
        os.makedirs(os.path.dirname(os.path.join(self.d, name)), exist_ok=True)
        open(os.path.join(self.d, name), "w").write(text)
        subprocess.run(["git", "-C", self.d, "add", "-A"], check=True)
        subprocess.run(["git", "-C", self.d, "commit", "-qm", "c"], check=True)

    def test_clean_change_passes(self):
        self.commit("b.py", "y = 2\n")
        rc, res, _ = self.scan()
        self.assertEqual(rc, 0)
        self.assertEqual(res["secret_scan"]["conclusion"], "success")

    def test_secret_in_non_ascii_and_binary_looking_files(self):
        # SEC-FCP-0.2.1 Y-03
        key = "AKIA" + "ABCDEFGHIJKLMNOP"
        self.commit("src/cấu_hình.py", "aws = '%s'\n" % key)
        rc, res, _ = self.scan()
        self.assertEqual(res["secret_scan"]["conclusion"], "failure")
        self.commit("src/blob.py", "x = 1\x00\naws = '%s'\n" % key)
        rc, res, _ = self.scan()
        self.assertTrue(any(f["file"] == "src/blob.py" for f in res["secret_scan"]["findings"]))

    def test_secret_detected_value_not_printed(self):
        key = "AKIA" + "ABCDEFGHIJKLMNOP"
        self.commit("cfg.py", "aws = '%s'\n" % key)
        rc, res, out = self.scan()
        self.assertEqual(rc, 1)
        self.assertEqual(res["secret_scan"]["findings"][0]["file"], "cfg.py")
        self.assertNotIn(key, out + json.dumps(res))

    def test_dockerfile_without_image_tooling_blocks(self):
        self.commit("Dockerfile", "FROM python:3.12-slim\n")
        rc, res, _ = self.scan()
        self.assertEqual(rc, 1)
        self.assertEqual(res["images"][0]["scan"]["conclusion"], "unavailable")


class WorkflowStructureTest(unittest.TestCase):
    def setUp(self):
        with open(GATEKEEPER_WF) as fh:
            self.text = fh.read()
        self.wf = yaml.safe_load(self.text)

    def test_matrix_names_are_exact_check_names(self):
        gate = self.wf["jobs"]["gate"]
        self.assertEqual(gate["name"], "${{ matrix.check }}")
        self.assertEqual(sorted(gate["strategy"]["matrix"]["check"]), sorted(checks.CHECKS))
        self.assertFalse(gate["strategy"]["fail-fast"])
        self.assertEqual(gate["if"], "${{ always() }}")

    def test_no_filters_and_minimal_permissions(self):
        on = self.wf.get("on", self.wf.get(True))
        pr = on["pull_request"]
        for f in ("paths", "paths-ignore", "branches-ignore", "branches"):
            self.assertNotIn(f, pr)
        self.assertEqual(self.wf["permissions"], {})
        for name in ("ci-run", "security-scan"):
            self.assertEqual(self.wf["jobs"][name]["permissions"], {"contents": "read"})
        self.assertNotIn("${{ secrets.", self.text)

    def test_actions_pinned_to_full_sha(self):
        for wf in glob.glob(os.path.join(ROOT, "factory-config/github/workflows/*.yml")) + \
                  glob.glob(os.path.join(ROOT, ".github/workflows/*.yml")):
            with open(wf) as fh:
                text = fh.read()
            for use in re.findall(r"uses:\s*(\S+)", text):
                self.assertRegex(use, r"^[\w.-]+/[\w.-]+@[0-9a-f]{40}$", "%s in %s" % (use, wf))

    def test_head_sha_from_event_and_no_checkout_credentials(self):
        self.assertIn("github.event.pull_request.head.sha", self.text)
        for job in self.wf["jobs"].values():
            for step in job.get("steps", []):
                if "actions/checkout" in str(step.get("uses", "")):
                    self.assertFalse(step["with"]["persist-credentials"])


class QAWorkflowTest(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(ROOT, "factory-config/github/workflows/factory-qa.yml")) as fh:
            self.text = fh.read()
        self.wf = yaml.safe_load(self.text)

    def job_text(self, name):
        return yaml.safe_dump(self.wf["jobs"][name])

    def test_secrets_are_confined(self):
        self.assertIn("ANTHROPIC_API_KEY", self.job_text("assess"))
        self.assertNotIn("QA_APP", self.job_text("assess"))
        self.assertIn("QA_APP_PRIVATE_KEY", self.job_text("publish"))
        self.assertNotIn("ANTHROPIC", self.job_text("publish"))
        self.assertEqual(self.wf["jobs"]["assess"]["permissions"], {"contents": "read"})

    def test_prerequisites_and_review_profile(self):
        prep = self.job_text("prepare")
        for c in ("factory/pr-hygiene", "factory/self-test", "factory/ci", "factory/config-integrity"):
            self.assertIn(c, prep)
        self.assertIn("--settings .claude/profiles/review.json", self.text)
        self.assertIn("/etc/claude-code/managed-settings.json", self.text)
        self.assertIn("the assessment modified the deliverable", self.text)

    def test_publisher_runs_no_candidate_code(self):
        steps = self.wf["jobs"]["publish"]["steps"]
        project = [s for s in steps if s.get("with", {}).get("path") == "project"][0]
        self.assertNotIn("ref", project["with"])  # default branch, read as data
        self.assertNotIn("python3 project/", self.job_text("publish"))


class RulesetTest(unittest.TestCase):
    def load(self, name):
        with open(os.path.join(ROOT, "tools/github/rulesets/%s.json" % name)) as fh:
            return json.load(fh)

    def test_main_requires_all_checks_from_actions_without_bypass(self):
        r = self.load("R-MAIN")
        self.assertEqual(r["bypass_actors"], [])
        rsc = next(x for x in r["rules"] if x["type"] == "required_status_checks")["parameters"]
        self.assertEqual(sorted(c["context"] for c in rsc["required_status_checks"]), sorted(checks.CHECKS))
        self.assertTrue(all(c["integration_id"] == 15368 for c in rsc["required_status_checks"]))
        pr = next(x for x in r["rules"] if x["type"] == "pull_request")["parameters"]
        self.assertTrue(pr["require_code_owner_review"] and pr["dismiss_stale_reviews_on_push"])

    def test_evidence_lock_has_no_bypass(self):
        lock = self.load("R-EVID-LOCK")
        self.assertEqual(lock["bypass_actors"], [])
        self.assertEqual({x["type"] for x in lock["rules"]}, {"deletion", "non_fast_forward"})
        self.assertEqual([a["actor_id"] for a in self.load("R-EVID")["bypass_actors"]], ["{{QA_APP_ID}}"])


if __name__ == "__main__":
    unittest.main()
