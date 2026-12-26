"""Static instruction contracts; not live skill execution or GitHub publication tests."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "pi-agent/skills"
REFERENCE = SKILLS / "factory-engineering-workflow/references/project-verification.md"


def text(relative):
    return (SKILLS / relative).read_text(encoding="utf-8")


class ProjectVerificationTests(unittest.TestCase):
    def reference(self):
        self.assertTrue(REFERENCE.exists(), "repository-local verification contract missing")
        return REFERENCE.read_text(encoding="utf-8")

    def test_discovery_is_local_optional_and_scope_aware(self):
        content = self.reference()
        for required in (".agents/skills/verify-*/SKILL.md", ".claude/skills/verify-*/SKILL.md",
                         "repository root", "multiple", "all applicable", "absent",
                         "Do not generate", "user-global", "ambiguous"):
            self.assertIn(required, content)
        for relative in ("factory-deep-plan/SKILL.md", "factory-engineering-workflow/SKILL.md"):
            self.assertIn("project-verification.md", text(relative))

    def test_final_execution_and_durable_evidence_are_content_bound(self):
        content = self.reference()
        for required in ("exact feature commit", "SHA-256", "scripts", "output directory",
                         "commands", "exit codes", "screenshots", "assertions",
                         "failed", "blocked", "skipped", "cleanup", "changed",
                         "feature_verification", "Do not replace"):
            self.assertIn(required, content)
        self.assertIn("project-verification.md", text(
            "factory-engineering-workflow/references/recovery-completion.md"))
        self.assertIn("project-verification", text(
            "factory-persistent-state/references/factory-contract.md"))

    def test_publication_requires_proof_section_not_local_only_links(self):
        content = text("factory-publish-feature/SKILL.md")
        for required in ("project-verification.md", "Verification proof", "sanitized",
                         "local paths", "upload", "exact feature commit"):
            self.assertIn(required, content)
        github = text("factory-publish-feature/references/github.md")
        self.assertIn("Verification proof", github)
        self.assertIn("proof", text("factory-publish-feature/references/recovery.md"))

    def test_safety_and_failure_do_not_silently_waive_checks(self):
        content = self.reference()
        for required in ("secrets", "production", "permission", "timeouts", "draft",
                         "block", "not passing", "authority", "Do not install",
                         "external", "sanitized", "local paths"):
            self.assertIn(required, content)

    def test_readme_describes_optional_factory_use(self):
        content = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Verification proof", content)
        self.assertNotIn("No factory integration", content)


if __name__ == "__main__":
    unittest.main()
