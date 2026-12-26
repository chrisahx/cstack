"""Static generator-instruction checks, not proof of generated app automation."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROMPT = ROOT / "pi-agent/prompts/create-verification-skill.md"


class CreateVerificationSkillTests(unittest.TestCase):
    def text(self):
        return PROMPT.read_text(encoding="utf-8")

    def test_prompt_and_project_root_destination(self):
        text = self.text()
        front = text.split("---", 2)[1]
        self.assertNotRegex(front, r"(?m)^name:")
        self.assertIn('argument-hint: "[app or feature focus]"', front)
        self.assertEqual(text.count("$ARGUMENTS"), 1)
        self.assertFalse((ROOT / "pi-agent/skills/create-verification-skill").exists())
        description = re.search(r"(?m)^description: (.+)$", front)
        self.assertIsNotNone(description)
        self.assertLessEqual(len(description.group(1)), 1024)
        for required in (".agents/skills/verify-<app>/", ".claude/skills/verify-<app>/",
                         "repository root", "Pi", "OpenCode", "Codex", "Claude Code",
                         "agent running this prompt"):
            self.assertIn(required, text)
        for unsupported in ("allowed-tools:", "disable-model-invocation:", ".cursor/skills/"):
            self.assertNotIn(unsupported, text)

    def test_requires_executable_helpers_not_only_instructions(self):
        text = self.text()
        for required in ("working scripts", "skill's own `scripts/`", "nonzero",
                         "timeout", "clean up only resources owned by that run",
                         "CLI", "browser automation", "assert", "screenshots"):
            self.assertIn(required, text)
        self.assertNotIn("references/output-contract.md", text)

    def test_proof_is_content_bound_and_survives_cleanup(self):
        text = self.text()
        for required in ("source revision", "local changes tested", "exit codes",
                         "after cleanup", "failure evidence", "draft", "unverified",
                         "rerun", "skipped or blocked checks", "final changes"):
            self.assertIn(required, text)

    def test_safety_and_feature_maintenance_are_explicit(self):
        text = self.text()
        for required in ("production", "secrets", "overwrite", "bounded",
                         "new features, bug fixes and refactors", "dependencies", "shared",
                         "do not create a feature map", "per-feature documentation"):
            self.assertIn(required, text)

    def test_local_links_resolve_and_readme_explains_usage(self):
        for link in re.findall(r"\]\(([^)]+)\)", self.text()):
            if "://" not in link and not link.startswith("#"):
                self.assertTrue((PROMPT.parent / link.split("#")[0]).exists(), link)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for required in ("/create-verification-skill", ".agents/skills/verify-", "OpenCode"):
            self.assertIn(required, readme)


if __name__ == "__main__":
    unittest.main()
