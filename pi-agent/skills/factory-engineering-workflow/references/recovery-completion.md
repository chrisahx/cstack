# Recovery and feature completion

## Session recovery

Use the `factory-persistent-state` contract; this reference adds orchestration decisions, not fields or new recovery authority. Read the current canonical record and verify identity, schema, revision, referenced manifest/artifacts, approval evidence and writer ownership. Load only relevant tasks and decisions. Compare against actual Git refs, worktree registration and cleanliness, full object IDs, ancestry and actual agent run information if available. State is a recorded claim until verified.

- If another orchestrator may be active, stop mutations. A state revision is not a lock.
- If a pending operation exists, reconcile it using the relevant supporting skill before any other consequential action. Preserve intent and evidence. A failed or timed-out tool call does not prove that no side effect occurred.
- A recorded `building` or `agent_review` task with no observable run status is uncertain, not necessarily stopped. Never duplicate a possibly live writer or review. Inspect available run information and artifacts; if identity/outcome cannot be established, request human resolution. Preserve task worktree and branch.
- If a task has a candidate but its approval or current snapshot differs, invalidate stale candidate approval through the normal contract; preserve old evidence. Do not approve current HEAD automatically.
- If integration may have already advanced the feature branch, use `factory-integrate-task` recovery to verify exact prepared commit, intended tree delta and checks; never replay blindly. Do not reset the feature branch to make a journal entry match.
- If a recorded integrated commit is no longer reachable from the feature branch, stop dependent dispatch and integration, record the discrepancy and seek resolution. Never assume the user's branch history should be rewritten.
- If the approved plan identity has changed or material new constraints emerge, use `factory-deep-plan` revision and renewed approval. Reconcile live workers before mutations. Preserve integrated history.

After reconciliation, return approved intent, current revision, actual feature identity, tasks by status, known live/unknown assignments, inbox, pending operation and blockers. Resume only from verified gates and authorized execution. If recovering for status only, inspect read-only and report discrepancies without writing them. Do not infer completion or permission from a Markdown note or agent report.

## Completion gate

All of the following must be true before setting workflow `completed`:

1. Current plan approval and manifest bytes are verified. The current plan covers the objective. All required tasks are integrated and their recorded commits are reachable from the exact feature tip. Cancelled or superseded tasks count only as explicitly removed from the required scope in the current approved plan; they never satisfy dependencies. Verify that replacements cover necessary behavior.
2. All required candidate and integration evidence is accounted for. There is no unresolved consequential pending operation, required blocker, or active/uncertain writer that could affect the result. Retained cleanup resources may remain if safely accounted for, with no pending ambiguous operation.
3. The canonical feature branch/checkout is the intended local branch, clean and stable for verification. Capture its full current commit ID. Verify the plan's feature-level acceptance criteria, required integration/regression tests, repository-required checks and any relevant end-to-end checks at that exact snapshot. Use appropriate isolated test resources and honor repository rules. Do not silently skip unavailable checks, bypass hooks, alter product code or invent tests. Record exact commands, exit codes, actual outcomes, limitations and any explicit exceptions authorized for that snapshot.
4. Recheck the branch tip, checkout integrity and plan identity after verification. A changed feature tip or tracked changes invalidate the verification for completion. If checks fail or essential behavior is unverified, record the blocker and return to planning or remediation. For corrective changes to already integrated work, use a new/revised approved plan and reviewable corrective tasks; do not silently edit or undo integrated code.
5. Persist immutable feature-level evidence under `evidence/`, binding plan identity, required task integration commits, verified feature commit, actual checks and remaining authorized limitations. Set `feature_verification` to its evidence reference and workflow `status` to `completed` using the canonical state contract and atomic checkpoint. Reread the record. Do not repurpose per-task `verification` as feature-level evidence.

If an explicitly authorized subsequent change invalidates feature completion, reconcile and replan as required; preserve previous completion evidence. Do not mark an unverified new tip complete. No auto-push, PR creation, or merge into the default branch. Archive only via the separate `factory-persistent-state` operation when requested and all required accounting is complete.

## Final report

Report objective, workflow ID, final plan version and manifest identity, feature branch and exact verified tip, task IDs and integrated commits, actual feature checks and any authorized exceptions, residual risks, retained worktrees/refs, evidence location, and publication status (local only unless separately authorized). Keep the summary short; detailed history lives in durable evidence.
