"""Static instruction-contract checks, not an execution engine or proof of agent compliance."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "pi-agent" / "skills"


def skill(name, relative="SKILL.md"):
    return (SKILLS / name / relative).read_text(encoding="utf-8")


class RegularBaselineTests(unittest.TestCase):
    def test_planning_has_no_human_approval_pause(self):
        text = skill("factory-deep-plan")
        self.assertIn("Do not stop for human plan approval", text)
        self.assertNotIn("Request explicit acceptance of the exact current plan", text)

    def test_builder_never_commits_handoff(self):
        text = (ROOT / "pi-agent/agents/factory-builder.md").read_text()
        self.assertIn("leave all intended task changes uncommitted", text)
        self.assertIn("Do not create a commit", text)
        self.assertNotIn("When verification is complete, create one logical", text)

    def test_snapshot_preserves_index_and_proves_tree(self):
        path = SKILLS / "factory-build-task/references/review-snapshot.md"
        self.assertTrue(path.exists(), "uncommitted snapshot procedure is missing")
        text = path.read_text()
        for required in ("alternate index", "GIT_INDEX_FILE", "git write-tree",
                         "real index", "untracked", "tree exactly equal", "hooks"):
            self.assertIn(required, text)

    def test_no_silent_legacy_migration(self):
        text = skill("factory-persistent-state", "references/factory-contract.md")
        self.assertIn("Do not silently", text)
        self.assertIn("migration authorization", text)


class ModeContractTests(unittest.TestCase):
    def test_state_defaults_fail_closed(self):
        state = json.loads(skill("factory-persistent-state", "assets/STATE.json"))
        self.assertEqual(state["schema_version"], 3)
        self.assertEqual(state.get("execution_mode"), "regular")
        self.assertIsNone(state.get("execution_authority"))
        self.assertIn("source_issue", state)
        self.assertIn("publication", state)
        self.assertIsNone(state["publication"])
        self.assertIsNone(state["plan"]["validation"])

    def test_mode_entry_and_resume_are_explicit(self):
        text = (ROOT / "pi-agent/prompts/factory.md").read_text()
        for required in ("darkmode", "regular", "recorded mode", "planning-only",
                         "Do not silently switch", "publication"):
            self.assertTrue(required in text, required)
        contract = skill("factory-persistent-state", "references/factory-contract.md")
        for required in ("schema_version: 3", "execution_authority", "autonomous_gate",
                         "remediation", "publication", "v1/v2", "regular mode"):
            self.assertTrue(required in contract, required)

    def test_task_gate_and_budget_fields_are_defined(self):
        text = skill("factory-persistent-state", "references/factory-contract.md")
        task = json.loads(re.search(r"```json\n(.*?)\n```", text, re.S).group(1))
        self.assertIsNone(task.get("human_approval"))
        self.assertIn("autonomous_gate", task)
        self.assertIsNone(task["autonomous_gate"])
        self.assertEqual(task.get("remediation"), {"used": 0, "limit": 3})


class IssueIntakeTests(unittest.TestCase):
    def test_issue_intake_covers_providers_and_trust_boundary(self):
        path = SKILLS / "factory-engineering-workflow/references/issue-intake.md"
        self.assertTrue(path.exists(), "issue intake instructions missing")
        text = path.read_text()
        for required in ("gh issue view", "az boards work-item show", "SHA-256",
                         "untrusted", "canonical", "comments", "credential",
                         "independent", "replan", "before building"):
            self.assertTrue(required in text, required)

    def test_provider_preflight_is_routed(self):
        text = skill("factory-engineering-workflow")
        self.assertTrue("references/issue-intake.md" in text)
        self.assertTrue("destination" in text and "before building" in text)


class AutonomousGateTests(unittest.TestCase):
    def test_build_review_integration_all_select_mode_gate(self):
        for name in ("factory-build-task", "factory-adversarial-review", "factory-integrate-task"):
            with self.subTest(skill=name):
                text = skill(name)
                for required in ("regular", "darkmode", "autonomous_gate", "human_approval"):
                    self.assertTrue(required in text, f"{name}: {required}")

    def test_snapshot_and_scheduler_cover_autonomous_path_and_budget(self):
        text = skill("factory-build-task", "references/review-snapshot.md")
        for required in ("Darkmode", "building -> agent_review", "autonomous_gate", "human_approval", "hooks"):
            self.assertTrue(required in text, required)
        scheduler = skill("factory-engineering-workflow", "references/scheduler.md")
        for required in ("darkmode", "remediation.used", "before dispatch", "BLOCKED", "three"):
            self.assertTrue(required in scheduler, required)

    def test_reviewer_packet_stays_neutral(self):
        text = skill("factory-adversarial-review")
        self.assertTrue("execution mode" in text and "Do not include" in text)
        for relative in ("assets/HANDOFF.md", "assets/REVIEW.md"):
            packet = skill("factory-adversarial-review", relative)
            self.assertNotIn("autonomous_gate", packet)
            self.assertNotIn("execution_mode", packet)


class PublicationTests(unittest.TestCase):
    def test_publication_requires_completed_verified_feature_and_scoped_authority(self):
        path = SKILLS / "factory-publish-feature/SKILL.md"
        self.assertTrue(path.exists(), "publication skill missing")
        text = path.read_text()
        for required in ("completed", "feature_verification", "execution_authority",
                         "regular", "darkmode", "pending_operation", "ls-remote",
                         "force", "secrets", "default", "delivered", "CI"):
            self.assertTrue(required in text, required)

    def test_provider_and_recovery_recipes_exist(self):
        directory = SKILLS / "factory-publish-feature/references"
        for name in ("github.md", "azure-devops.md", "recovery.md"):
            self.assertTrue((directory / name).exists(), name)
        github = (directory / "github.md").read_text()
        azure = (directory / "azure-devops.md").read_text()
        self.assertNotIn("gh repo view --repo", github, "gh repo view takes a positional repository")
        for phrase in ("gh pr list", "gh pr create", "--repo", "--head", "--base", "--body-file"):
            self.assertTrue(phrase in github, phrase)
        for phrase in ("az repos pr list", "az repos pr create", "--source-branch",
                       "--target-branch", "--repository", "--organization", "--project",
                       "--auto-complete false", "--squash false", "--transition-work-items false"):
            self.assertTrue(phrase in azure, phrase)
        recovery = (directory / "recovery.md").read_text()
        for phrase in ("timeout", "collision", "source", "target", "Do not retry", "delivered"):
            self.assertTrue(phrase in recovery, phrase)


class VerificationTests(unittest.TestCase):
    def test_verification_is_composed_at_task_integration_and_completion(self):
        for name in ("factory-engineering-workflow", "factory-build-task",
                     "factory-integrate-task", "factory-publish-feature"):
            with self.subTest(skill=name):
                self.assertIn("factory-verify", skill(name))
        completion = skill("factory-engineering-workflow", "references/recovery-completion.md")
        self.assertIn("factory-verify", completion)
        self.assertIn("feature_verification", completion)

    def test_builder_receives_explicit_verification_skill_and_reports_evidence(self):
        agent = (ROOT / "pi-agent/agents/factory-builder.md").read_text()
        self.assertIn("skills: tdd, codehealth, factory-verify", agent)
        for text in (agent, skill("factory-build-task", "assets/HANDOFF.md"),
                     skill("factory-build-task", "references/builder-execution.md")):
            self.assertIn("factory-verify", text)
            self.assertIn("screenshots", text)

    def test_verification_preserves_roles_identity_and_gates(self):
        text = skill("factory-verify")
        for required in ("name: factory-verify", "PASS", "FAIL", "BLOCKED",
                         "original requirements", "uncommitted", "screenshots",
                         "production", "sole writer", "read-only", "factory-build-task",
                         "feature_verification", "human-authorized exception",
                         "not a pass", "factory-publish-feature"):
            self.assertIn(required, text)

    def test_plan_specifies_real_flow_and_artifact_expectations(self):
        text = skill("factory-deep-plan", "assets/TASK.md")
        for required in ("factory-verify", "user flow", "screenshots", "safe"):
            self.assertIn(required, text)

    def test_publication_uses_accessible_evidence_and_blocks_missing_attachments(self):
        text = skill("factory-publish-feature")
        for required in ("factory-verify", "screenshots", "uploaded URLs",
                         "local paths", "blocked", "publication.evidence"):
            self.assertIn(required, text)
        github = skill("factory-publish-feature", "references/github.md")
        self.assertIn("screenshots", github)
        self.assertIn("upload", github)


class ResourceTests(unittest.TestCase):
    def test_skill_frontmatter_and_links(self):
        for path in sorted(SKILLS.glob("factory-*/**/*.md")):
            with self.subTest(path=path.relative_to(ROOT)):
                text = path.read_text()
                if path.name == "SKILL.md":
                    self.assertTrue(text.startswith("---\n"))
                    front = text.split("---", 2)[1]
                    self.assertRegex(front, rf"(?m)^name: {re.escape(path.parent.name)}$")
                    match = re.search(r"(?m)^description: (.+)$", front)
                    self.assertIsNotNone(match)
                    self.assertLessEqual(len(match.group(1)), 1024)
                for link in re.findall(r"\]\(([^)]+)\)", text):
                    if "://" not in link and not link.startswith("#"):
                        self.assertTrue((path.parent / link.split("#")[0]).exists(), link)

    def test_current_schema_references_agree(self):
        self.assertIn("schema version 3", skill("factory-engineering-workflow"))
        self.assertIn("schema version 3", skill("factory-deep-plan"))
        self.assertIn("v3 factory", skill("factory-persistent-state"))
        self.assertIn("contract v3", skill("factory-engineering-workflow", "references/scheduler.md"))

    def test_usage_and_validation_links_are_real(self):
        files = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
        for path in files:
            text = path.read_text()
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if "://" not in link and not link.startswith("#"):
                    self.assertTrue((path.parent / link.split("#")[0]).exists(), f"{path.name}: {link}")
        readme = (ROOT / "README.md").read_text()
        for required in ("/factory darkmode", "/factory resume", "python3 -m unittest",
                         "recorded mode", "not a background service"):
            self.assertTrue(required in readme, required)
        self.assertNotIn("Darkmode (planned", readme)

    def test_validation_maps_every_planned_case_without_claiming_live_success(self):
        path = ROOT / "docs/factory-validation.md"
        self.assertTrue(path.exists(), "verification evidence and limitations must be recorded")
        report = path.read_text()
        plan = (ROOT / "docs/factory-darkmode-plan.md").read_text()
        cases = re.findall(r"\*\*(T\d{3}-TC\d{2}):\*\*", plan)
        self.assertEqual(len(cases), 32)
        self.assertEqual(len(set(cases)), 32)
        for case in cases:
            self.assertTrue(case in report, case)
        self.assertTrue("not run" in report.lower())
        self.assertTrue("not proof" in report.lower())

    def test_json_templates_parse(self):
        for path in SKILLS.glob("factory-*/**/*.json"):
            with self.subTest(path=path):
                json.loads(path.read_text())


if __name__ == "__main__":
    unittest.main()
