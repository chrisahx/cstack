# Worktree and candidate checks

For the orchestrator. Examples assume Git CLI and an already approved factory task. Substitute validated actual paths, branch names and full object IDs; quote arguments, use argv APIs where possible, and never interpolate untrusted strings into executable shell syntax. These are instructions, not an executable script. Follow repository policy and the `factory-persistent-state` contract.

## Inspect before creating

Run in the canonical checkout:

```bash
git rev-parse --show-toplevel
git worktree list --porcelain
git status --porcelain=v1 --untracked-files=all
git rev-parse --verify "refs/heads/$FEATURE_BRANCH^{commit}"
git show-ref --verify "refs/heads/$TASK_BRANCH"
```

A missing task ref is expected for a new assignment; distinguish not-found from other errors. Verify the chosen path is unused and authorized. Use a unique branch such as `factory/<workflow-id>/T001` and a dedicated directory outside the primary checkout, subject to repository policy. Verify each dependency's recorded integrated commit is in the feature tip's ancestry, e.g. `git merge-base --is-ancestor "$DEPENDENCY_COMMIT" "$BASE"`. A nonzero result does not establish integration. Confirm BASE is the actual intended feature tip. Do not copy untracked primary files into the worktree.

After checkpointing the creation intent, a possible command is:

```bash
git worktree add -b "$TASK_BRANCH" "$WORKTREE" "$BASE"
```

Never use force, branch-reset options, or blind cleanup. Inspect the result before committing the state outcome. If an extension creates its own worktree, use only one creation mechanism and verify it matches the intended assignment; otherwise stop. Never start a builder in an unintended second worktree.

## Verify assignment and uncommitted review snapshot

Before the selected mode-specific gate there is no new candidate commit. Verify assignment, HEAD, status, intended staged/unstaged/untracked changes and full base-to-working-tree scope using [review snapshot procedure](review-snapshot.md). Capture an exact tree with an alternate index, leaving the real index and files intact; persist a complete binary patch and manifest. In regular mode present for lazygit and stop before committing; in darkmode proceed only through the verified autonomous snapshot/commit procedure under actual startup authority. Clean status is not a readiness requirement at this gate.

## Verify the candidate after acceptance and commit creation

Only the orchestrator creates the candidate under the snapshot procedure after regular explicit human acceptance or darkmode verified readiness; prove the actual selected gate, not an invented human approval. Then use these checks and verify full candidate-tree equality with the accepted snapshot:

```bash
git worktree list --porcelain
git -C "$WORKTREE" rev-parse --show-toplevel
git -C "$WORKTREE" rev-parse --git-common-dir
git -C "$WORKTREE" symbolic-ref --short HEAD
git -C "$WORKTREE" rev-parse HEAD
git -C "$WORKTREE" status --porcelain=v1 --untracked-files=all
git -C "$WORKTREE" merge-base --is-ancestor "$BASE" "$CANDIDATE"
git -C "$WORKTREE" log --oneline "$BASE..$CANDIDATE"
git -C "$WORKTREE" diff --stat "$BASE" "$CANDIDATE" --
git -C "$WORKTREE" diff --name-status "$BASE" "$CANDIDATE" --
git -C "$WORKTREE" diff --check "$BASE" "$CANDIDATE" --
git -C "$WORKTREE" diff "$BASE" "$CANDIDATE" --
```

Resolve the common Git directory to an absolute path before comparing repository identity. Verify the actual candidate exists and matches both HEAD and the assigned branch ref. Verify ancestry, inspect the entire commit range for unrelated commits or merges, and inspect actual diff and acceptance evidence. An empty diff or unexpected history needs explicit resolution, not fabricated task completion. `diff --check` is a whitespace check, not correctness verification. Porcelain status does not list ignored files by default; check relevant ignored artifacts if they could contaminate tests or a candidate. Do not delete unknown files. A clean status does not establish that no process is still writing.

Persist reports and evidence with unique names (e.g. `evidence/T001/<candidate-full-id>/builder-report-<operation-id>.md`). Preserve original evidence and referenced approvals. For pre-commit human inspection provide the actual worktree, base/snapshot HEAD/tree IDs and complete immutable diff artifact including intended new files; for post-commit evidence also provide real base/candidate IDs. Do not require a candidate commit before the human can inspect files. A moved feature branch does not automatically invalidate a task candidate, but it does not prove that the patch still integrates safely; defer that check to integration. If changes to dependencies or approved contracts invalidate the task, block and reconcile through planning.

## Recovery and concurrency

Use one orchestrator writer, check actual run status when available, and serialize state-changing operations using the existing pending operation protocol. Separate worktree creation and agent dispatch intent/outcome checkpoints. On failure inspect actual refs, paths, registration and run state; do not repeat an ambiguous dispatch. Parallel builders must not share a writable checkout, task branch or conflicting external resources. Revisions should preserve human changes and original candidate commits. Keep failed or incomplete worktrees available until their ownership and recovery are resolved. Cleanup belongs to integration or an explicitly authorized recovery operation, not this skill.
