# Recovery and Cleanup

Use the existing factory `pending_operation` journal, `last_operation`, task status and immutable evidence. Do not invent a separate state machine. Before each operation record ID, kind, task ID, UTC start time, preconditions, expected outcome and evidence; write artifacts first, then atomically checkpoint via `factory-persistent-state`. Keep a single pending operation at a time. During integration preserve intermediate evidence (patch digest, original tip, prepared tree and commit, test results) before advancing to subsequent steps. This makes the operation recoverable but does not guarantee atomicity across Git and state.

## Reconcile a pending operation

Read actual Git refs, objects, parent/tree identities, worktree registration and cleanliness, in-progress Git operations and any active processes. Confirm writer ownership. Do not mutate until the previous outcome is established. If a target advanced unexpectedly, never infer success from a matching subject line or patch-id.

| Observation | Action |
| --- | --- |
| Scratch creation pending; expected path absent and no registration or active creation | Record verified noncompletion; retry only after reconciliation and fresh preconditions. |
| Scratch creation pending; unique registered detached worktree at intended tip, no unexpected content | Record verified creation; continue only after resolving the pending operation. |
| Scratch creation ambiguous or path owned by someone else | Preserve journal and resources, stop. |
| Target still at original tip; scratch contains partially applied or uncommitted changes | Preserve changes. Determine actual operation outcome; do not blindly reapply or discard. Block if uncertain. |
| Target still at original tip; prepared commit exists and exact delta is proven | Recover prepared evidence; repeat missing safe verification only, then resume after rechecking authorization and target. |
| Target exactly at prepared commit; original parent and reviewed tree delta proven | Recover required combined verification evidence or rerun safe checks against the exact commit. Mark integrated only when all required checks are established. Never apply patch again. |
| Target at a later descendant or another commit | Stop for explicit reconciliation; ancestry alone is not proof of correct integration or current feature validity. |
| Target advanced but tests failed or checkout is dirty | Record actual branch state and evidence, block affected work; seek authorized recovery. Do not automatically reset, revert, abort, stash or remove anything. |
| Missing commit, conflicting approval, unexpected ref, unknown process or unverifiable journal | Preserve pending state and report uncertainty; no new consequential operations. |

For a known failed integration, record the reconciled operation outcome, set `blocked` and retain resources. Once the blocker is resolved, resume only from the last verified safe gate. If code needs changing, use `factory-build-task` and invalidate candidate approvals; if the plan changes, use `factory-deep-plan` and record renewed orchestrator validation, without a human plan-approval gate. Do not mark an unverified feature commit integrated. Keep affected dependents blocked until the integrated result is verified and reconciled. If a target contains unverified code, suspend further dispatch/integration based on it.

## Cleanup is a separate operation

Only after the integration outcome and evidence are durably committed to state:

1. Identify exactly the task and scratch worktrees from recorded registration and the actual common Git directory. Never remove the primary checkout, a user-owned worktree, or resources for another task. Check actual run/process status; a clean worktree is not proof no writer remains. If unable to establish that no writer exists, retain it.
2. Verify expected HEAD/branch and absence of in-progress Git operations. Inspect tracked, untracked and ignored contents. Account for generated outputs; preserve user changes, unknown artifacts, unique evidence and any unintegrated commits. Do not run blanket clean commands. Ask for explicit resolution of anything not known disposable. Ensure referenced evidence remains accessible outside the worktree and the reviewed candidate commit remains reachable through a verified live reference.
3. Checkpoint one cleanup intent before removing a single worktree. Use ordinary `git worktree remove` with the exact absolute verified path and no force. Recheck registration and path existence; record the actual outcome. If removal fails or the path contains data, retain it. Never use `rm -rf` or `git worktree prune` as an automatic repair.
4. Checkpoint branch deletion separately if authorized, the branch is no longer checked out, its expected tip is verified, all work is accounted for and the reviewed object remains reachable from another retained ref. Prefer retaining the task branch for auditability: an integration squash commit does not necessarily keep the original candidate reachable. Use `git branch -d -- <verified-task-branch>` only when safe; if Git refuses, retain the branch. Never force-delete, rewrite or delete a user branch. Do not create archive refs silently merely to bypass deletion safety.
5. Update resource outcome and evidence through `factory-persistent-state`. Keep integrated identity and approval history. The `worktree`/`branch` record may retain historical identity; distinguish retained vs removed in the cleanup report so resume does not interpret intentional removal as a missing candidate. Do not null or overwrite identity needed for audits. Cleanup errors do not undo a verified task integration.

Illustrative inspection and removal (substitute verified values, check exit status):

```bash
git -C "$PRIMARY" worktree list --porcelain
git -C "$SCRATCH" status --porcelain=v1 --untracked-files=all --ignored
git -C "$PRIMARY" worktree remove "$SCRATCH"
git -C "$PRIMARY" worktree list --porcelain
```

Apply the same checks to the builder worktree independently. A completed task can retain worktrees or branches if cleanup cannot safely proceed; report those resources and the reason. Do not claim physical removal unless verified. Do not mark an entire workflow complete or archived in this skill.
