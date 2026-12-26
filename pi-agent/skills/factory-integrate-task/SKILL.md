---
name: factory-integrate-task
description: Safely integrate a mode-gated and independently reviewed software factory task into the local feature branch. Use for serialized Git integration, stale-base checks, combined-code verification, recovery of pending integration operations, and safe task worktree cleanup. Never push or merge into the default branch.
---

# Factory Integrate Task

Integrate exactly the reviewed intent, not whatever currently happens to be in a worktree. Prefer one logical commit per task. Builders may run concurrently; integration and other consequential state mutations are serialized. The orchestrator owns this skill; do not delegate integration to a builder or reviewer. Never use integration as an opportunity to edit product code.

## 1. Establish eligibility

Read `factory-persistent-state` and its factory contract before mutating anything. Reconcile workflow identity, single-writer ownership, Git resources and pending operations. If a pending operation exists, use its recovery procedure before initiating another. A status query is not permission to integrate. Require a workflow execution request or explicit integration authorization consistent with the factory prompt.

- Require task status `approved`, an orchestrator-validated current plan manifest (verify validation evidence and referenced bytes), matching task specification hash and applicable decisions, and all dependencies verified integrated on the target feature branch. Respect recorded reconciliation after replanning. Check actual feature branch identity and ancestry, not stored labels alone.
- Require a current mode-specific gate and independent agent_review PASS for the same task, plan/manifest/spec, base and candidate commit. Verify immutable mode and actual execution authority. In regular mode require genuine human_approval and snapshot-to-candidate full-tree equality, with autonomous_gate null. In darkmode require human_approval null and a complete autonomous_gate bound to startup authority and this exact verified candidate/tree. Verify actual provenance/Git, immutable reports and checks; a stored status is insufficient. Neither readiness nor human approval substitutes for independent PASS. Never silently replace a candidate with HEAD.
- Verify full Git object IDs, assigned task branch, registered worktree, repository identity, clean candidate worktree, no active writer, base ancestry and full base-to-candidate range. Reject unexplained merges, unrelated commits, empty patches or missing evidence. Read [Git integration checks](references/git-integration.md).
- Verify the canonical primary checkout is on the recorded local feature branch (not a default/protected branch), clean, and free of in-progress Git operations. Do not switch branches or stash user work to make this true. Record its full current tip. Preserve unrelated work and verify the feature branch history and task dependencies. Require exclusive control of the target checkout while integrating; a state revision is not a lock.
- If a plan or candidate changes, return through the appropriate planning/build/human/agent gates. If evidence, ownership or authorization is missing, block safely. Do not repair state by guessing.

## 2. Check stale-base safety

The candidate is the complete reviewed `base_commit..candidate_commit` patch. Require the recorded base to be an ancestor of the current feature tip. A moved tip is not itself a review failure: independent tasks may have integrated since this task started.

For v0.1 use a conservative unchanged-path policy. Enumerate all changed paths in the reviewed range with rename detection disabled and NUL-safe parsing. Compare their complete Git tree entries (presence, object ID, mode/type) between the base and current feature tip. If any touched path differs, or there is a path/type collision, changed contract, dependency or material semantic concern, stop and send the task back through `factory-build-task` or `factory-deep-plan` as appropriate. Do not automatically rebase, resolve conflicts, use three-way patch application, or transfer approvals to a modified candidate. Even a clean Git application does not establish semantic compatibility. See [Git integration checks](references/git-integration.md).

## 3. Prepare the integration candidate

Use a temporary detached integration worktree based on the exact current feature tip, separate from the primary checkout and the builder's worktree. Choose a unique authorized path, verify ownership and registration, and keep it outside the product tree. Checkpoint worktree creation intent and verified outcome with the existing pending-operation protocol; do not start if another operation is unresolved. Record the scratch path and original feature tip in durable evidence.

Transition `approved -> integrating` only with a durable pending integration operation. Record preconditions (task/approval identities, target ref and expected tip, scratch path, reviewed patch digest, state revision), expected outcome, and evidence references. Keep the operation pending until its outcome is known; use immutable intermediate evidence for recovery. Do not initiate another consequential operation while it is ambiguous.

Export the exact reviewed binary-capable Git diff, apply it without three-way fallback to the scratch index/worktree, and check the staged result against the approved path set and expected candidate tree entries. Use the checks in [Git integration checks](references/git-integration.md); never rely on patch-id, a commit message, or diff statistics alone. Fail closed if unsupported content, hooks, filters or tools prevent exact verification. Do not bypass repository hooks or alter configuration to force success.

Create one local commit in the scratch worktree using the repository's commit conventions, with task provenance in its message where permitted. Verify its sole parent is the expected feature tip; verify its complete tree delta matches the approved path set and exact candidate entries and contains no additional changes. Record the full resulting commit ID before attempting to advance the feature ref. A new integration commit ID is expected; it is not a new builder candidate if the reviewed change is demonstrably unchanged.

## 4. Verify the combined codebase and advance the feature branch

Use `factory-verify` to run the task's required integration checks, relevant regression checks and applicable combined real-flow scenarios on the scratch integration commit, with repository-required setup and safe isolated test resources. Capture content-bound results and screenshots where applicable, preserving artifacts in canonical evidence before scratch cleanup. The plan governs required checks; record actual commands, exit codes, results, skips and any explicitly authorized exceptions. Never silently skip failing or unavailable checks. Verify HEAD, tree and worktree integrity again after tests. Tests must not change the reviewed result or create unaccounted-for data. Avoid leaking secrets in evidence.

If checks fail or are insufficient, keep the target branch unchanged, preserve scratch and task resources, record the verified failure and route remediation through the normal review loop. If the required fix changes product code, it needs a new candidate, fresh selected-mode gate and independent PASS. Darkmode rebuild/corrective assignments consume the shared originating-task remediation budget before dispatch; block at the limit rather than reset it. If it changes the plan, replan and record fresh orchestrator validation first; no human plan-approval gate.

Immediately before advancing the feature branch, recheck state ownership, plan validation and candidate approvals, dependencies, target checkout cleanliness, expected target tip, scratch commit and test evidence. If the target tip has moved, stop; do not automatically advance or reuse tests against a different combined tree. With exclusive target ownership and a proven direct parent, fast-forward only the recorded feature branch to the tested integration commit (see reference). Do not push. Verify the exact resulting branch tip and clean checkout. Run any required checks that specifically need the primary checkout; if they fail, leave the task non-integrated, preserve evidence and stop for resolution. Never automatically reset a feature branch after publication to it.

Persist the observed integration result and combined verification evidence against the exact resulting commit. Use `factory-persistent-state` to set `integrated_commit` and transition `integrating -> integrated` only after all required checks pass; record the operation outcome and clear `pending_operation` atomically. Keep builder verification and integration verification distinct. Do not set workflow `feature_verification` or claim the entire feature complete from one task's checks. Return control to the scheduler; it recomputes readiness from actual integrated dependencies.

## 5. Recover failures and interrupted operations

Follow [recovery and cleanup](references/recovery-cleanup.md). Reconcile the original tip, prepared commit, reviewed tree delta, actual target ref, scratch/task worktrees and evidence. Do not rerun an ambiguous cherry-pick/apply/merge or reset a branch to match the journal. If the target already advanced to the verified integration commit, recover verification rather than applying the patch again. If the outcome is uncertain, preserve the pending record and stop. Record known failures as `blocked` at the last verified safe gate. Do not unlock dependencies on unverified integration.

## 6. Cleanup after durable integration

Only after `integrated` and its evidence are durable, consider removing known disposable scratch and builder worktrees. Verify exact registration, repository ownership, expected HEAD/branch, clean status including ignored/untracked content, no active process and no unique user data or required evidence. Never force-remove. Checkpoint each cleanup operation separately. Retain the original reviewed candidate object via a live reference (e.g. retain the task branch) whenever approval history depends on it. Use safe branch deletion only if authorized and evidence remains reachable; a squashed task branch may legitimately need retention. Do not force-delete branches. Cleanup failure does not invalidate a verified integration; report retained resources. See [recovery and cleanup](references/recovery-cleanup.md).

## Return contract

Use [integration report](assets/INTEGRATION.md). Return task and plan/spec identity, base and candidate IDs, original feature tip, resulting integration commit if verified, actual checks and limitations, evidence paths, state status/revision, cleanup outcome, blockers and next safe action. Keep historical evidence immutable. Stop at this skill's boundary: no new builder dispatch, final feature completion, push, or default-branch merge. Prompt-level rules do not provide a mechanical lock, sandbox or authorization guarantee.
