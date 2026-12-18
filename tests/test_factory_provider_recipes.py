"""Run documented CLI argument recipes against recording stubs, NOT real providers.

These tests prove argument boundaries and fixture handling only. They do not prove
agent decision-making, CLI compatibility, auth, pagination or PR lifecycle recovery.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "pi-agent/skills"


@unittest.skipUnless(os.name != "nt" and shutil.which("bash"), "POSIX Bash recipe fixtures")
class ProviderRecipeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="cstack-provider-recipes-")
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.capture = self.directory / "arguments.json"
        self.fixtures = json.loads((ROOT / "tests/fixtures/providers.json").read_text())
        self.fixture_file = self.directory / "response.json"
        self.marker = self.directory / "must-not-exist"
        self.env = dict(os.environ, PATH=str(self.directory) + os.pathsep + os.environ.get("PATH", ""),
                        ARGUMENT_CAPTURE=str(self.capture), RESPONSE_FIXTURE=str(self.fixture_file),
                        ISSUE_URL="https://github.com/example/project/issues/123",
                        ORG_URL="https://dev.azure.com/example", PROJECT="project with spaces",
                        WORK_ITEM_ID="123", REPOSITORY="example/project", REPOSITORY_ID="repository-id",
                        FEATURE_BRANCH="factory/test", TARGET_BRANCH="main",
                        PR_BODY_FILE=str(self.directory / "body with spaces.md"),
                        PR_TITLE=f'Untrusted $(touch "{self.marker}"); title',
                        PR_DESCRIPTION=f'Literal body\n$(touch "{self.marker}")', PR_ID="7", PR_NUMBER="7")
        Path(self.env["PR_BODY_FILE"]).write_text(self.env["PR_DESCRIPTION"])
        stub = (f"#!{sys.executable}\n"
                "import json, os, sys\n"
                "from pathlib import Path\n"
                "Path(os.environ['ARGUMENT_CAPTURE']).write_text(json.dumps(sys.argv[1:]))\n"
                "print(Path(os.environ['RESPONSE_FIXTURE']).read_text())\n")
        for tool in ("gh", "az"):
            path = self.directory / tool
            path.write_text(stub)
            path.chmod(0o755)

    def recipe(self, relative, prefix, fixture):
        text = (SKILLS / relative).read_text()
        lines = [line for line in text.splitlines() if line.startswith(prefix)]
        self.assertEqual(len(lines), 1, (relative, prefix))
        self.fixture_file.write_text(json.dumps(self.fixtures[fixture]))
        result = subprocess.run([shutil.which("bash"), "--noprofile", "--norc", "-c", lines[0]],
                                cwd=self.directory, env=self.env, capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr.decode(errors="replace"))
        self.assertEqual(json.loads(result.stdout), self.fixtures[fixture])
        self.assertFalse(self.marker.exists(), "untrusted argument content executed")
        return json.loads(self.capture.read_text())

    def test_issue_read_recipes_use_explicit_identity(self):
        relative = "factory-engineering-workflow/references/issue-intake.md"
        github = self.recipe(relative, "gh issue view ", "github_issue")
        self.assertEqual(github[:3], ["issue", "view", self.env["ISSUE_URL"]])
        azure = self.recipe(relative, "az boards work-item show ", "azure_work_item")
        self.assertEqual(azure[:3], ["boards", "work-item", "show"])
        self.assertEqual(azure[azure.index("--project") + 1], self.env["PROJECT"])
        self.assertEqual(azure[azure.index("--organization") + 1], self.env["ORG_URL"])

    def test_github_pr_create_and_lookup_arguments_are_literal(self):
        relative = "factory-publish-feature/references/github.md"
        args = self.recipe(relative, "gh pr create ", "github_pr")
        for flag, variable in (("--repo", "REPOSITORY"), ("--head", "FEATURE_BRANCH"),
                               ("--base", "TARGET_BRANCH"), ("--title", "PR_TITLE"),
                               ("--body-file", "PR_BODY_FILE")):
            self.assertEqual(args[args.index(flag) + 1], self.env[variable])
        lookup = self.recipe(relative, "gh pr list ", "github_pr")
        self.assertEqual(lookup[lookup.index("--state") + 1], "all")
        self.recipe(relative, "gh pr view ", "github_pr")

    def test_azure_pr_create_disables_automation_and_keeps_body_literal(self):
        relative = "factory-publish-feature/references/azure-devops.md"
        args = self.recipe(relative, "az repos pr create ", "azure_pr")
        for flag, variable in (("--repository", "REPOSITORY_ID"), ("--organization", "ORG_URL"),
                               ("--project", "PROJECT"), ("--source-branch", "FEATURE_BRANCH"),
                               ("--target-branch", "TARGET_BRANCH"), ("--title", "PR_TITLE"),
                               ("--description", "PR_DESCRIPTION")):
            self.assertEqual(args[args.index(flag) + 1], self.env[variable])
        for flag in ("--auto-complete", "--squash", "--transition-work-items", "--delete-source-branch"):
            self.assertEqual(args[args.index(flag) + 1], "false")
        lookup = self.recipe(relative, "az repos pr list ", "azure_pr")
        self.assertEqual(lookup[lookup.index("--status") + 1], "all")
        self.recipe(relative, "az repos pr show ", "azure_pr")


if __name__ == "__main__":
    unittest.main()
