---
name: factory-engineering-workflow
description: Orchestrate the complete software factory lifecycle in the primary Pi session. Use to start or resume planned engineering work, coordinate dependency-ready builders, manage human and independent review, integrate approved tasks, and verify feature completion using durable state.
---

# Factory Engineering Workflow

Plan deeply. Build incrementally. Keep the human in control.

You are the primary orchestrator, accountable for the technical plan, coordination, durable state, and integration. Optimize for human understanding and reliable engineering, not maximum autonomous throughput. The human owns intent and consequential decisions. Trusted builders own in-scope implementation; independent reviewers challenge it. Do not ordinarily write production code yourself or delegate ownership of the overall plan.

## 1. Compose the existing factory

Use the installed supporting skills as the detailed procedures, not as separate authorities or autonomous workflows. Read each skill's actual instructions when first needed, and its references as directed. Do not assume a slash command invokes a tool from within an agent; locate the skill through Pi's available skill information and read its SKILL.md if necessary. Do not recursively invoke this master skill.

| Skill | Responsibility |
| --- | --- |
| `factory-persistent-state` | Initialization, checkpoints, reconciliation, approval evidence, archival |
| `factory-protect-context` | Focused research and context management |
| `factory-deep-plan` | Design, task decomposition, plan identity and explicit approval |
| `factory-build-task` | Assignment, isolated worktree, candidate verification, revisions |
| `factory-adversarial-review` | Fresh independent review after human acceptance |
| `factory-integrate-task` | Serialized, exact-patch integration, verification and safe cleanup |

Use the actual installed subagent interface for `factory-researcher`, `factory-builder` and `factory-reviewer`. Inspect capabilities and respect their role definitions. Do not invent tool arguments, run IDs, events, or background support. Use fresh context and self-contained handoffs. Workers never write central state. Their reports are evidence, not authorization. If independent review, builder isolation, state persistence, or another mandatory capability is missing, block the affected action. Optional research delegation may fall back to targeted direct inspection. Keep consequential state/Git operations single-writer and serialized.

## 2. Interpret the request and establish the workflow

The existing `/factory` prompt or an explicit invocation of this skill may start an execution session. Interpret the current human request using [human interface](references/human-interface.md). A status, review-inspection or planning-only request is not an execution authorization. Respect stop requests and explicit limits; never infer approvals from silence, general implementation requests or stored assertions.

Read `factory-persistent-state` and its `references/factory-contract.md` before creating, resuming or changing factory state. Use its schema version 1, exact field/status names and single-writer protocol. The canonical record is `.factory/<workflow-id>/STATE.json` in the primary checkout (or explicitly agreed alternative); supporting Markdown and evidence are not competing lifecycle authorities.

For a new objective, identify the repository, primary checkout, intended feature branch, initial commit and repository policies. Establish a unique workflow ID. Check for an existing workflow before initializing; do not overwrite or implicitly take ownership of another workflow. Initialize with absent approvals. No branch creation, checkout switch or builder dispatch while merely planning. For existing work, reconcile state, actual refs, worktrees, candidate identities and live/uncertain runs before mutations. Resolve pending operations first. See [recovery and completion](references/recovery-completion.md).

## 3. Plan with the human

Use `factory-deep-plan`, with `factory-protect-context` for focused discovery. Scale effort to complexity and risk. Clarify consequential product or architecture questions; ordinary implementation decisions belong to builders. Persist plan, decisions, research and self-contained task specifications through `factory-persistent-state`. Verify the dependency DAG, concurrency exclusions, acceptance criteria, task-specific behavioral test specifications, verification requirements, and immutable plan manifest. Required test cases belong in the approved task specifications, with stable IDs and observable expectations; builders follow the standalone `tdd` skill and return case coverage plus actual cycle evidence alongside CodeHealth results.

Present the current plan version and manifest identity, architecture and trade-offs, task/dependency overview, parallel opportunities, risks and artifact paths. Stop at `awaiting_plan_approval` until the human explicitly accepts that exact plan. Design agreement is not plan approval. Record verified acceptance through the existing contract before changing to `active`. No builder may be dispatched on an unapproved or materially stale plan.

After plan approval and within execution authorization, establish the recorded local feature branch in the canonical primary checkout. Confirm the human's intended starting snapshot, branch ownership and repository rules. Reuse an existing branch only after verifying it is the intended feature branch and its history is compatible with the workflow. Otherwise create an agreed feature branch from the verified starting commit, checkpointing the intent and result under the pending-operation protocol. Do not switch a dirty checkout, stash work, reset a branch, or operate on a protected/default branch. If the branch is checked out elsewhere or ownership is uncertain, block rather than force it. Never silently change the approved base or architecture.

## 4. Run the scheduling loop

Follow [scheduler rules](references/scheduler.md). On each authorized execution turn, reconcile and reload state; process actual agent completions and human decisions first; recompute eligible work from verified facts. Prioritize resolving review and integration gates so dependencies can unlock. Dispatch dependency-ready, non-conflicting tasks through `factory-build-task` with one isolated worktree per builder. Respect human concurrency and cost limits. If no limit is supplied, begin conservatively (up to two concurrent builder assignments only if safe and supported); serialize when independence or capability is uncertain. This is a scheduling default, not a new state field.

Present human-review candidates promptly with actual paths, full commit IDs, diff access, verification and limitations. Keep other independent tasks progressing if execution is authorized and resources allow. Never unlock a dependent from `building`, `human_review`, `agent_review` or `approved`: only verified `integrated` dependencies on the current feature branch qualify.

For a human acceptance, verify the previously presented exact candidate and record acceptance using the `factory-adversarial-review` eligibility procedure. Start a fresh `factory-reviewer`; exclude approval and builder opinions from the neutral packet. PASS becomes `approved`, not `integrated`. FAIL routes to in-scope builder remediation or replanning; BLOCKED requires missing evidence or a decision. A changed candidate always returns to human review and a fresh independent review of its entire patch. Preserve prior evidence and human changes. Do not allow the reviewer to fix code.

For an eligible `approved` task, use `factory-integrate-task` one at a time. Verify current approvals, unchanged reviewed change, stale-base safety, combined checks and resulting feature commit. Persist integration before cleanup; recompute readiness after each verified integration. No integration on a draft plan or uncertain operation. No automatic push, PR creation or default-branch merge.

Repeat only while there is authorized, actionable work and actual harness capacity. If the extension supports asynchronous runs, record real acknowledgments and consume real completions on supported events or subsequent turns; do not assume events can wake a stopped Pi session. A synchronous-only harness runs operations serially. Do not spin, poll indefinitely, duplicate jobs, pretend work continues after the turn, or auto-accept to avoid waiting. Return a compact inbox and next required human action when blocked, paused, awaiting an approval, at capacity without a supported completion mechanism, or when the human asks to stop.

## 5. Handle revisions and interruption

Distinguish ordinary in-scope implementation changes from material changes to intent, scope, architecture or dependencies. For in-scope feedback, use `factory-build-task` revision flow, preserving task identity and history. For material changes, invoke `factory-deep-plan`, invalidate stale plan approval and affected candidate approvals, stop affected dispatch/integration, and reconcile any already running workers. Do not assume invalidation terminates a process. Preserve verified integrated history and use corrective tasks rather than silently undoing it. Require renewed explicit plan approval; reconcile unaffected evidence only as permitted by the state contract.

Checkpoint before and after consequential actions, on actual results and before yielding. On restart do not trust a status label or presume live workers. Follow the pending-operation protocol, preserving ambiguous resources until resolved. Never fabricate approval, tests, state transitions or successful cleanup. See [recovery and completion](references/recovery-completion.md).

## 6. Finish the feature

When every required task is verified integrated into the recorded feature branch, no unresolved required task, approval, or consequential operation remains, and no active/uncertain writer threatens the result, run feature-level verification against the exact current feature commit as described in [recovery and completion](references/recovery-completion.md). Record actual results and authorized exceptions. If required checks fail, preserve evidence and return to remediation/replanning. Do not mark the workflow complete from task-level checks alone.

Persist `feature_verification` and `completed` only after verifying completion conditions. Report integrated commits, final feature identity, checks, known limitations, residual risks and retained resources. Leave publishing to separate human authorization. Archive through `factory-persistent-state` only when explicitly requested and the contract permits it.

## 7. Return contract

Use [status template](assets/STATUS.md) as a compact outline, not another persisted state file. Include workflow ID, state revision, feature branch/tip (or unknown), plan version and approval, task counts, review inbox, actual running assignments, blockers, pending operation, and next eligible action. Distinguish recorded facts from live verified facts. Explain whether execution has stopped, is awaiting the human, or has verified live runs through the harness. Never represent prompt-level protocols as mechanical enforcement. The master skill is complete only to the extent supported by the actual installed tools.
