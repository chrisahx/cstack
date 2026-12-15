# Software Factory State Contract — v1

This profile is used by the primary Pi factory orchestrator. It complements the existing `factory` prompt and `factory-researcher`, `factory-builder`, and `factory-reviewer` definitions. It does not replace their authority or approval gates.

## Layout and ownership

Use `.factory/<workflow-id>/` in the canonical primary checkout (not a builder worktree), if repository policy permits. Resolve the real absolute path once and store it. Use a unique, path-safe workflow ID (lowercase letters, digits and hyphens). Do not follow untrusted path redirects or write outside the intended workspace. If this path is unsuitable, obtain authorization for an alternative and record it. Exclude local state from product commits: check repository ignore policy, and if permitted use the repository-local Git exclude mechanism for `/.factory/`; otherwise keep state outside the checkout with an explicitly agreed location. Never stage operational state accidentally.

```
.factory/<workflow-id>/
  STATE.json
  PLAN.md
  DECISIONS.md
  RESEARCH.md
  tasks/T001.md
  reviews/T001.md
  evidence/...
```

Only `STATE.json`, `PLAN.md` and `DECISIONS.md` are required at initialization; create the other files on demand. `PLAN.md` is the current human-readable plan; individual task files are self-contained handoffs. Preserve immutable approved snapshots and revision-specific review artifacts under `evidence/`. `DECISIONS.md` records decision ID, date, decision, rationale and affected tasks. `RESEARCH.md` stores concise findings and source references. Never overwrite evidence that a recorded approval depends on.

The orchestrator alone writes central state. Researchers, builders and reviewers return reports through their existing contracts. The state record must not be copied as a separate authority into each worktree.

## Canonical state

Use `assets/STATE.json` relative to the skill directory as a starting template (replace null placeholders for the workflow identity at initialization). JSON is the canonical lifecycle record; Markdown documents hold intent and evidence. Do not independently maintain task status in multiple files. Use `schema_version: 1` and increment `revision` once per committed update. Paths to workflow artifacts are relative to the workflow directory; Git worktree paths are absolute. Use full Git object IDs obtained from Git, not abbreviated display hashes. Timestamps are ISO 8601 UTC.

Top-level keys:

- `schema_version`, `revision`, `workflow_id`, `objective`, `status`, `updated_at`.
- `repository`: canonical `primary_checkout`, `feature_branch`, `initial_commit` (nullable until established).
- `plan`: `version` (0 before a draft), `path`, `snapshot`, `sha256`, `approval` (null unless explicitly granted). Hash an immutable plan manifest covering the exact plan, task specifications and applicable decision versions. The manifest lists artifact paths and hashes; verify referenced bytes as well as the manifest hash.
- `tasks`: object keyed by stable task ID (e.g. T001). Do not reuse IDs.
- `pending_operation`: null or one serialized consequential operation record.
- `last_operation`: null or the last reconciled operation record, including result and evidence. Preserve previous consequential records when necessary in `evidence/`.
- `blockers`: array of unresolved workflow-level blocker descriptions.
- `feature_verification`: null or evidence reference for final checks against the exact feature-branch commit.

Workflow status: `planning`, `awaiting_plan_approval`, `active`, `blocked`, `completed`, `archived`. A workflow may be active while individual tasks are blocked. Completion requires all required tasks integrated and feature-level verification recorded.

Each task contains at least:

```json
{
  "title": "Implement session validation",
  "spec_path": "tasks/T001.md",
  "plan_version": 1,
  "spec_sha256": null,
  "dependencies": [],
  "status": "pending",
  "blocker": null,
  "worktree": null,
  "branch": null,
  "agent_run_id": null,
  "base_commit": null,
  "candidate_commit": null,
  "human_approval": null,
  "agent_review": null,
  "verification": null,
  "integrated_commit": null
}
```

Null means not established or not applicable, never implicitly approved. Store actual run IDs only when the extension returns them. Candidate commit is the tip; base-to-candidate identifies a range if more than one commit was necessary. Store full object IDs for both. `verification` references evidence with commands, outcomes, skips, and the tested candidate; integration verification is separate evidence tied to the resulting feature commit.

## Lifecycle

```
pending / blocked -> ready -> building -> human_review
human_review -> agent_review -> approved -> integrating -> integrated
human_review / agent_review -> building (revision requested)
building / agent_review / integrating -> blocked (missing evidence or failure)
```

This is the normal lifecycle, not permission to skip checks. `ready` requires an approved current task specification, all dependencies verified integrated into the feature branch, and no known unsafe concurrency conflicts. `building` requires an assigned worktree and base. `human_review` requires a verified committed candidate and clean worktree, plus the required verification or explicit documented exception. `agent_review` requires explicit human acceptance for that exact candidate. `approved` requires passing independent review for the same identity. `integrating` requires a durable pending integration operation. `integrated` requires verified integration and combined-code checks. Cleanup is a subsequent checkpoint, not a prerequisite for marking a verified integration; record retained worktrees and cleanup blockers.

Any new candidate or changed reviewed patch invalidates both candidate approvals and returns through human review and independent review. A failed reviewer returns actionable feedback to the builder, or marks blocked for missing evidence. Changes to the approved plan invalidate plan approval until renewed; stop affected dispatch and integration. Re-evaluate affected tasks and downstream dependencies, preserving integrated history; do not automatically undo integrated code. Unchanged tasks may retain candidate evidence only after explicit reconciliation with the newly approved plan and confirmation that the relevant task/decision contract is unchanged. Record the rationale; otherwise re-review. A blocked or interrupted task resumes only at the last verified safe gate. Do not treat all blocked tasks as ready or redispatch a potentially live agent. Cancelled or superseded tasks may be recorded as `cancelled` with reason; they cannot satisfy a dependency.

Validate task references, uniqueness and acyclic dependencies before scheduling. Recompute ready/blocked status from verified dependencies and approval context, not merely from stored labels.

## Approval and evidence identities

Plan approval records the human's explicit decision, timestamp, plan version, manifest SHA-256, and evidence reference to the actual acceptance (minimal excerpt or session/message reference when available). No invented references. Candidate approval records task ID, approved plan version, task spec hash, base commit, candidate commit, timestamp, and actual human acceptance evidence. Independent agent review records the same identity, reviewer run ID if available, PASS/FAIL/BLOCKED, timestamp, and immutable report reference. Retain superseded review evidence, but clear current approval pointers when they become invalid. Do not treat a text file claiming approval as authorization when provenance is uncertain.

Before accepting a task, verify the displayed candidate is still current and no uncommitted changes exist. Human edits must be included in a new committed candidate and reviewed. Do not silently transfer approvals to changed patches. The feature branch may advance due to other tasks; the integration skill must verify that the approved patch still applies unchanged and that combined checks pass.

## Pending operation and crash recovery

Use a record with `id`, `kind`, `task_id` (nullable), `started_at`, `preconditions`, `expected_outcome`, and `evidence` for operations that change Git/resources or launch an agent. Persist it before the operation. Serialize these state-changing actions, not the execution of independent builders. On completion, save verified outcome and state together; if a dispatch is asynchronous, distinguish acknowledged launch from implementation completion. Preserve task run IDs separately. Never issue a second consequential operation while the first is ambiguous. A missing agent ID after a crash does not establish that no agent was launched.

On resume, inspect `git worktree list --porcelain`, `git status --porcelain` in relevant worktrees, actual HEADs and branch refs, full object existence and ancestry (`git merge-base --is-ancestor` where applicable). Check the extension's actual run status if supported. Check the feature branch and the task's base/candidate identity against stored state. For a pending integration, compare the pre-operation tip, intended patch and resulting commit evidence; a clean branch or a similar commit message alone is insufficient. Verify combined checks before finalizing integration. If identity cannot be established, stop and request human resolution. Do not rerun cherry-pick, reset, abort, remove worktrees or kill agents automatically to make recorded state match reality.

After an integrated task is verified, record the resulting commit and verification evidence before deleting anything. Cleanup must be separately recorded and only target the known clean disposable task worktree/branch, per orchestrator policy. If cleanup failed, preserve the integration result and report the remaining resources.

## Example resume output

```
Workflow: authentication | revision 12 | plan v1 approved
Integrated: T001 (verified on feature branch)
Human review: T002 (candidate verified; path provided)
Blocked: T003 (depends on T002)
Unknown: none
Pending operations: none
Next: human review T002; do not integrate before both approvals.
```

## Limits

This v1 is a prompt-level protocol, not a locking or transaction service. The filesystem update and Git operations are not a single transaction. True concurrent orchestrator ownership, automatic invariant enforcement, tamper-resistant approvals and background scheduling require a later extension or scripts. Keep the first implementation single-orchestrator and local.
