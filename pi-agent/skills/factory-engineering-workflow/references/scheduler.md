# Scheduler — factory contract v3

The orchestrator owns scheduling, not implementation. This is a decision procedure for the existing state contract, not a new state machine, background service or second lifecycle record. Read `factory-persistent-state/references/factory-contract.md` from the installed skill before changing state. Keep operational data in the canonical workflow location.

## Readiness and conflicts

A task is dispatchable only when its task spec and decision contract match the current orchestrator-validated plan manifest, the feature branch is established, and every declared dependency is `integrated` with its exact recorded integration commit reachable from the actual feature tip. Validate unique IDs, all dependency references and acyclicity. A cancelled task is not a satisfied dependency. If the DAG is invalid or a dependency is missing, return to planning.

Check actual live or uncertain assignments, pending candidates and integration work. Compare intended touchpoints, shared interfaces, schemas, fixtures, generated files, build configuration, test resources and other side effects. Worktrees isolate Git checkout files, not databases, ports, credentials or other shared services. If the conflict risk cannot be established, serialize or block. Recheck at dispatch time, not merely when the plan was created. Do not dispatch a replacement for a possibly live writer. Do not reuse stale run IDs or assume queued jobs have started.

Respect explicit resource limits. In the absence of a human limit, start with at most two concurrent safe builder assignments, lowering to one for synchronous-only or uncertain execution. Count live and uncertain writers against capacity. Reviewers/researchers are separate assignments but must also respect available resources and snapshot stability. Avoid speculative fan-out. Favor tasks that unblock actual downstream work, then stable task ID as a deterministic tie breaker; reviewable size and correctness take priority over throughput. Do not impose global phase barriers unless the plan requires them.

## Turn-based scheduling procedure

1. Interpret the current request. For status or inspection only, stop after the read-only response. For a paused workflow, require a continuation request before new dispatch or integration. The pause is a human/session instruction, not a new lifecycle status.
2. Reconcile canonical state, immutable mode, actual execution authority, selected gate evidence, ownership, real Git refs and run status. Resolve any ambiguous `pending_operation` before another consequential operation. If safe ownership is uncertain, stop mutations globally. Record discrepancies, not guesses.
3. Handle actual completed assignments or explicit human feedback. Route builder reports to `factory-build-task` candidate verification; reviewer reports to `factory-adversarial-review` validation. Preserve stale results as history; do not accept them for a changed identity. Each checkpoint is serialized and reloaded before the next consequential action.
4. Validate/revalidate plans via factory-deep-plan without human plan approval. Follow the build skill's snapshot procedure. In regular mode verify the exact presented snapshot and genuine acceptance before an identical-tree commit; changed content needs new presentation/acceptance. In darkmode verify startup authority, snapshot and checks, commit as orchestrator, record autonomous_gate and leave human_approval null; go directly from building to agent_review. Both require fresh independent review. No implicit batch acceptance or invented human approval.
5. Surface regular human_review promptly and wait for actual task acceptance/feedback; independent safe tasks can continue. Darkmode never waits for per-task acceptance but must block on missing evidence/authority, unknown writers or exhausted budget. For each automatic remediation assignment, check the shared three-assignment limit and durably increment remediation.used with assignment identity before dispatch. Include review fixes, integration rebuilds and originating corrective lineage; never reset on resume/replan/replacement. Stop earlier for identical failures without a justified next step. BLOCKED is not FAIL and does not authorize speculative fixes, waived tests or blind retries.
6. Integrate eligible `approved` tasks sequentially through `factory-integrate-task`. After each integration, verify the updated feature tip, checkpoint and recompute dependency readiness. If a task-specific failure does not threaten ownership, plan validity or shared state, isolate that blocker and allow unrelated safe work. If an operation is ambiguous, stop all consequential mutations until reconciled.
7. Select and dispatch ready non-conflicting builders through `factory-build-task` within capacity. Each assignment receives the latest appropriate verified feature tip, own task branch/worktree, approved specification, and required evidence. Never start a dependent from another worker's unintegrated commit. Checkpoint each resource creation and launch as required; a verified asynchronous launch may clear its launch operation while the actual run remains `building`.
8. Re-evaluate only on observed changes. For synchronous execution, process the result immediately. For supported asynchronous execution, consume actual completion events or inspect on a subsequent authorized turn. Do not invent a completion notification, infinite loop or background guarantee. If no actionable work remains, return a compact status and yield control. If all required tasks are integrated, run final verification instead of creating artificial tasks. Once locally completed, route authorized darkmode delivery (or separately authorized regular publishing) to factory-publish-feature. Reconcile pending remote operations before any retry; local completion is not PR delivery.

## State routing

| Observed state | Permitted next action |
| --- | --- |
| `pending` | Re-evaluate readiness after orchestrator plan validation and dependency integration |
| `ready` | `factory-build-task` dispatch if all preconditions still hold |
| `building` | Inspect actual run, validate uncommitted snapshot; regular goes to human_review, darkmode to verified orchestrator commit/autonomous gate and agent_review; recover interruption before retry |
| `human_review` | Present exact uncommitted snapshot; wait for acceptance before orchestrator commit creation, or route feedback |
| `agent_review` | Fresh independent review or validation of its actual report |
| `approved` | `factory-integrate-task` after rechecking eligibility |
| `integrating` | Reconcile existing pending integration; never start a second one |
| `integrated` | Retain evidence; eligible dependency if reachable; cleanup separately |
| `blocked` | Resolve recorded reason; resume from last verified safe gate |
| `cancelled` | Preserve history; do not dispatch or satisfy dependencies |

Task statuses are shared; human_review is regular-only. Missing/invalid mode blocks. Status labels alone do not authorize actions. Use the existing contract for actual transitions. Do not promote every blocked task to ready, or move an interrupted build directly to approved. If evidence is missing, preserve the last verified safe state. An active workflow can contain blocked tasks; use workflow `blocked` when progress is globally blocked, and report exact reasons. Never invent statuses such as `paused`, `reviewed`, or `done` in STATE.json.

## Illustrative schedule

T001 and T002 have no dependencies and non-overlapping changes. T003 depends on T001; T004 depends on T002 and T003. Dispatch T001 and T002 if supported. In regular mode when T001 enters human review, T002 may continue. In darkmode verified T001 proceeds directly through orchestrator commit/autonomous gate to fresh independent review; there is no human acceptance pause. Acceptance of T001 permits an exact-content orchestrator commit, then independent review; PASS permits integration. Only after T001 is verified integrated may T003 start from the updated feature tip, provided it does not conflict with T002. T004 remains pending until both recorded prerequisite commits are in the feature branch. If T002's patch overlaps new changes, use the `factory-integrate-task` skill's conservative stale-base policy; do not silently rebase or bypass review.
