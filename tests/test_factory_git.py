"""Exercise the documented Git primitives locally; no real providers or agents run."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


@unittest.skipUnless(shutil.which("git"), "Git is required for disposable-repository checks")
class GitProtocolTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory(prefix="cstack-factory-test-")
        self.addCleanup(self.scratch.cleanup)
        self.directory = Path(self.scratch.name)
        self.repo = self.directory / "repo"
        self.repo.mkdir()
        self.env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_TERMINAL_PROMPT="0", LC_ALL="C")
        # Do not let a caller's Git index/worktree overrides escape this fixture.
        for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                     "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
            self.env.pop(name, None)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Factory Protocol Test")
        self.git("config", "user.email", "factory@example.invalid")
        self.git("config", "core.autocrlf", "false")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "core.filemode", "true")
        for name in ("modified.txt", "deleted.txt", "mode.sh"):
            (self.repo / name).write_bytes(b"baseline\n")
        self.git("add", "--", "modified.txt", "deleted.txt", "mode.sh")
        self.git("commit", "-qm", "base")
        self.base = self.git("rev-parse", "HEAD").strip().decode()
        self.git("switch", "-qc", "factory/test")
        self.capture_number = 0

    def command(self, *args, env=None):
        return subprocess.run(["git", "-C", str(self.repo), *args], env=env or self.env,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)

    def git(self, *args, env=None):
        result = self.command(*args, env=env)
        self.assertEqual(result.returncode, 0, (args, result.stderr.decode(errors="replace")))
        return result.stdout

    def tree(self, ref="HEAD"):
        return self.git("rev-parse", ref + "^{tree}").strip().decode()

    def capture(self, paths, head="HEAD"):
        self.capture_number += 1
        env = dict(self.env, GIT_INDEX_FILE=str(self.directory / f"index-{self.capture_number}"))
        self.git("read-tree", head, env=env)
        self.git("--literal-pathspecs", "add", "-A", "--", *paths, env=env)
        return self.git("write-tree", env=env).strip().decode()

    def change(self):
        (self.repo / "modified.txt").write_bytes(b"modified\n")
        (self.repo / "deleted.txt").unlink()
        (self.repo / "new file.txt").write_bytes(b"new\n")
        (self.repo / "binary.bin").write_bytes(b"\x00\xff\x01binary\x00")
        return ["modified.txt", "deleted.txt", "new file.txt", "binary.bin"]

    def commit_paths(self, paths, message="candidate"):
        self.git("--literal-pathspecs", "add", "-A", "--", *paths)
        self.git("commit", "-qm", message)
        return self.git("rev-parse", "HEAD").strip().decode()

    def test_snapshot_preserves_head_index_and_uncommitted_files(self):
        paths = self.change()
        self.git("add", "--", "modified.txt")
        index_path = Path(self.git("rev-parse", "--git-path", "index").strip().decode())
        if not index_path.is_absolute():
            index_path = self.repo / index_path
        before = index_path.read_bytes()
        tree = self.capture(paths)
        self.assertNotEqual(tree, self.tree(self.base))
        self.assertEqual(index_path.read_bytes(), before)
        self.assertEqual(self.git("rev-parse", "HEAD").strip().decode(), self.base)
        self.assertIn(b"??", self.git("status", "--porcelain=v1", "--untracked-files=all"))

    def test_binary_patch_reconstructs_full_tree(self):
        paths = self.change()
        tree = self.capture(paths)
        patch = self.git("diff", "--binary", "--full-index", "--no-renames", "--no-ext-diff",
                         "--no-textconv", "--src-prefix=a/", "--dst-prefix=b/", self.base, tree, "--")
        artifact = self.directory / "snapshot.patch"
        artifact.write_bytes(patch)
        env = dict(self.env, GIT_INDEX_FILE=str(self.directory / "reconstructed"))
        self.git("read-tree", self.base, env=env)
        self.git("apply", "--cached", str(artifact), env=env)
        self.assertEqual(self.git("write-tree", env=env).strip().decode(), tree)
        self.assertIn(b"binary.bin", patch)
        self.assertIn(b"deleted.txt", patch)

    @unittest.skipIf(os.name == "nt", "POSIX filenames and executable bits")
    def test_snapshot_supports_literal_paths_and_executable_modes(self):
        names = [":(glob)*.txt", "line\nbreak.txt"]
        for name in names:
            (self.repo / name).write_bytes(b"literal\n")
        (self.repo / "mode.sh").chmod(0o755)
        tree = self.capture(names + ["mode.sh"])
        entries = self.git("ls-tree", "-r", "-z", tree).split(b"\0")
        self.assertTrue(any(e.startswith(b"100755 blob ") and e.endswith(b"\tmode.sh") for e in entries))
        for name in names:
            self.assertTrue(any(e.endswith(b"\t" + name.encode()) for e in entries))

    def test_human_edit_and_staged_only_content_are_detectable(self):
        paths = self.change()
        accepted = self.capture(paths)
        (self.repo / "new file.txt").write_bytes(b"human edit\n")
        self.assertNotEqual(self.capture(paths), accepted)
        self.git("add", "--", "new file.txt")
        (self.repo / "new file.txt").write_bytes(b"different unstaged edit\n")
        staged_blob = self.git("rev-parse", ":new file.txt").strip()
        captured = self.capture(paths)
        working_blob = self.git("rev-parse", captured + ":new file.txt").strip()
        self.assertNotEqual(staged_blob, working_blob)

    def test_candidate_exact_tree_parent_and_revision_scope(self):
        paths = self.change()
        accepted = self.capture(paths)
        candidate = self.commit_paths(paths)
        self.assertEqual(self.tree(), accepted)
        self.assertEqual(self.git("rev-list", "--parents", "-n", "1", candidate).split(),
                         [candidate.encode(), self.base.encode()])
        self.assertFalse(self.git("status", "--porcelain=v1", "--untracked-files=all"))
        # Revisions stage only HEAD-relative edits; old deletions stay in the full patch.
        (self.repo / "modified.txt").write_bytes(b"revision\n")
        revision = self.capture(["modified.txt"])
        delta = self.git("diff", "--name-status", self.base, revision, "--")
        self.assertIn(b"D\tdeleted.txt", delta)
        self.assertIn(b"A\tbinary.bin", delta)
        self.assertEqual(self.git("rev-parse", "HEAD").strip().decode(), candidate)

    @unittest.skipIf(os.name == "nt", "POSIX hook execution fixture")
    def test_hook_mutation_and_existing_commit_recovery_identity(self):
        (self.repo / "modified.txt").write_bytes(b"reviewed\n")
        snapshot = self.capture(["modified.txt"])
        hook = self.repo / ".git/hooks/pre-commit"
        hook.write_text('#!/bin/sh\nprintf "hook mutation\\n" > modified.txt\ngit add -- modified.txt\n')
        hook.chmod(0o755)
        candidate = self.commit_paths(["modified.txt"])
        self.assertNotEqual(self.tree(), snapshot)
        self.assertEqual(self.git("rev-parse", "HEAD^").strip().decode(), self.base)
        # Read-only recovery can identify an existing mismatching commit, not re-commit it.
        self.assertEqual(self.git("rev-parse", "HEAD").strip().decode(), candidate)
        self.assertEqual(len(self.git("rev-list", self.base + "..HEAD").splitlines()), 1)

    def test_explicit_push_remote_recovery_and_nonfastforward_collision(self):
        remote = self.directory / "remote.git"
        self.git("init", "--bare", "-q", "-b", "main", str(remote))
        self.git("remote", "add", "publish", str(remote))
        (self.repo / "modified.txt").write_bytes(b"final feature\n")
        candidate = self.commit_paths(["modified.txt"])
        ref = "refs/heads/factory/test"
        absent = self.command("ls-remote", "--exit-code", "--refs", "publish", ref)
        self.assertEqual(absent.returncode, 2)
        self.git("push", "--porcelain", "--", "publish", candidate + ":" + ref)
        observed = self.git("ls-remote", "--exit-code", "--refs", "publish", ref).split()
        self.assertEqual(observed, [candidate.encode(), ref.encode()])
        # A crash after push can recover the exact remote identity without another write.
        self.assertEqual(self.git("ls-remote", "--exit-code", "--refs", "publish", ref).split(), observed)
        (self.repo / "modified.txt").write_bytes(b"another actor\n")
        other = self.commit_paths(["modified.txt"], "other actor")
        self.git("push", "--porcelain", "--", "publish", other + ":" + ref)
        rejected = self.command("push", "--porcelain", "--", "publish", candidate + ":" + ref)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertEqual(self.git("ls-remote", "--exit-code", "--refs", "publish", ref).split()[0], other.encode())
        self.assertEqual(self.command("ls-remote", "--exit-code", "--refs", "publish", "refs/heads/main").returncode, 2)


if __name__ == "__main__":
    unittest.main()
