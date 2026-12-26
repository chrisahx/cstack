---
name: factory-engineering-workflow
description: Orchestrate the software factory in regular or explicit darkmode execution. Plan and validate, coordinate isolated builders and independent review, integrate verified tasks, and in darkmode publish the final feature PR using durable state.
---

# Factory Engineering Workflow

Plan deeply. Build incrementally. Make mode and evidence explicit.

The primary session is the orchestrator. Own the plan, coordination, state and integration, not implementation details. Humans own product intent and consequential authority/safety decisions. Builders own in-scope code; fresh independent reviewers challenge it. This workflow is instruction-driven, not a daemon or mechanical permission boundary.

## 1. Compose the factory

Read supporting skills in full when first needed, references when directed. Use their actual instructions, not assumed slash-command tools. Do not recursively invoke this master skill.

| Skill | Responsibility |
| --- | --- |
| `factory-persistent-state` | State, exact identities, typed gates, recovery and archival |
| `factory-protect-context` | Focused research and self-contained handoffs |
| `factory-deep-plan` | Design, task decomposition, test specifications and orchestrator validation |
| `factory-build-task` | Worktrees, builders, snapshots, mode-specific candidate commits and revisions |
| `factory-verify` | Requirements-based task, integration and final-feature checks, real user flows and revision-bound evidence |
| `factory-adversarial-review` | Fresh independent review after the selected task gate |
| `factory-integrate-task` | Serialized exact-patch local integration and safe cleanup |
| `factory-publish-feature` | Authorized final feature push and provider PR, distinct from local completion |

Use the actual installed subagent interface for factory-researcher, factory-builder and factory-reviewer. Fresh context, self-contained handoffs, verified worktree working directories, real run IDs only. Workers never write central state. If builders, independent review, isolation or persistence are unavailable, block the affected action. Optional research can fall back to targeted direct inspection; disclose it. Serialize consequential operations and keep one orchestrator writer.

## 2. Establish request, mode and preflight

Follow [human interface](references/human-interface.md). A new execution request defaults to regular. Only explicit leading `darkmode` in the human's new execution request opts into autonomous task gates and the scoped final push/PR. Record actual request provenance and limits, not fabricated approval. Status/planning/inspection-only or empty requests authorize no mutations, regardless of darkmode wording. Respect stop/pause; report actual live/uncertain runs without claiming cancellation.

Read `factory-persistent-state` and its factory contract before state mutations. Use schema version 3 and exact fields/statuses. Canonical state is `.factory/<workflow-id>/STATE.json` in the primary checkout or agreed alternative. Resume reconciles mode/authority, state/refs/worktrees, pending operations and runs before action. Mode is immutable; do not silently switch or migrate legacy state. Missing/invalid mode or uncertain authority blocks.

Identify repository, canonical checkout, initial snapshot and intended feature branch; check existing workflows before initializing. Never overwrite another workflow or switch a dirty checkout. No branch creation or dispatch while merely planning. Relevant dirty primary files are not the committed base: resolve ownership and starting intent without stashing/resetting work.

For issue URLs read [issue intake and destination preflight](references/issue-intake.md). Resolve accessible requirements and actual code repository independently. In darkmode verify publication destination and capabilities **before building**; a unique safe remote/base may be inferred from verified configuration, ambiguity blocks. Plain objectives need no issue. Missing tools/auth are blockers, never permission to install or expose credentials.

## 3. Plan and validate automatically

Use factory-deep-plan and focused research. Clarify only consequential unresolved intent, authority or safety questions. Persist plan/decisions/task specs, exact manifest/hashes, test case IDs, acceptance/verification, DAG and concurrency exclusions. Record orchestrator `plan.validation`, present a compact visibility summary and proceed within execution authority. No human plan approval. Do not dispatch on stale/unvalidated task contracts.

Establish the recorded non-default feature branch locally from the verified intended snapshot under the pending-operation protocol. Verify ownership and refs, do not force reuse/reset branches or silently alter the base. Required dependencies must be integrated into this actual feature branch, not merely built or approved.

## 4. Schedule, gate, review and integrate

Follow [scheduler](references/scheduler.md). Reload/reconcile each authorized turn; consume actual completions and human feedback first; recompute dependency readiness and conflicts. Use one isolated worktree per builder. Respect human resource limits; absent limits, at most two concurrent safe builder assignments, or one when synchronous/uncertain. Worktree Git isolation is not a shared-service sandbox.

Use `factory-verify` for requirements-based checks and real-flow evidence, including screenshots for UI changes. Builders always return verified uncommitted changes; the orchestrator validates evidence against the exact snapshot before either task gate. Follow the build skill's snapshot/candidate procedure:
- **Regular:** present the complete snapshot/worktree for lazygit, stop the task in human_review, then on genuine acceptance verify unchanged content and commit exactly that tree as orchestrator. Record acceptance-to-commit mapping.
- **Darkmode:** after snapshot/required checks and startup-authority verification, commit that exact tree as orchestrator, record `autonomous_gate`, keep `human_approval` null, and go directly from building to agent_review. No per-task human acceptance request or invented approval.

Both routes require clean verified candidate, no active writer, current gate and applicable checks before a fresh factory-reviewer assignment. Keep reviewer packets neutral: no mode, human/autonomous gate opinions, builder confidence or previous verdict. Verify complete original-base-to-candidate coverage and actual identity before/after review. PASS means approved, not integrated. FAIL routes in-scope remediation through the builder; darkmode counts the durable shared three-assignment budget before dispatch. BLOCKED requires missing evidence/capability/decision, not blind retries. Any content/contract change clears current gates/review and repeats the mode-specific gate and fresh full-patch review.

Integrate only eligible approved tasks one at a time through factory-integrate-task, with selected gate and PASS current, exact patch unchanged, stale-base safety and combined checks. Persist verified integration before cleanup; unlock dependencies only from verified integrated commits. Task integration never pushes or creates a PR. Continue independent safe work while regular tasks await humans; never auto-accept to avoid waiting.

Run only while authorized actionable work and actual harness capacity exist. Synchronous tools run serially; async continuation requires real supported events or a subsequent turn. Do not spin/poll indefinitely, duplicate uncertain jobs or promise execution after Pi exits. Yield with concise mode, inbox, real runs, pending operation, blockers and next action.

## 5. Revisions and recovery

Use build-task for ordinary changes, deep-plan for material changes. Invalidate affected plan validation/gates/review; reconcile live workers without assuming invalidation stops processes. Replan/validate automatically within scope, ask for consequential unresolved intent. Preserve all integrated history, human edits and prior evidence. Darkmode budgets survive resume, replan and replacement-task lineage; no reset to escape failures. Extend only on explicit human instruction.

Checkpoint before/after consequential actions using the existing single pending operation. Resolve ambiguity before starting another action. See [recovery and completion](references/recovery-completion.md). Never fabricate tests, agent runs, approval, PR or successful cleanup.

## 6. Complete locally, then deliver if authorized

After all required tasks integrate, verify no unresolved required task/gate/operation/writer, current plan and exact feature tip, then use `factory-verify` to run feature-level checks and applicable real user flows, capturing final-tip evidence and screenshots. Persist feature_verification and completed only for that verified local result. Task-level checks alone are insufficient. Failed checks return to remediation/replanning, with the shared darkmode budget for originating corrective work.

For darkmode with verified scoped destination/authority, invoke factory-publish-feature: verify final tip/destination/checks again, push the designated feature ref without force, verify remote identity, create/recover the correctly targeted PR and report its real URL. Regular mode remains local unless separate explicit scoped publication authority is given. Publication has its own pending/pushed/delivered/blocked record; local completed is not delivered. Resume interrupted delivery without rebuilding completed tasks. Never merge/auto-complete the final PR, mutate issues, push the default branch or misrepresent pending CI. Archive only via persistent-state with delivery/resource accounting complete.

## Return contract

Use [status template](assets/STATUS.md) as a view, not duplicate state. Return workflow/revision, immutable mode and authority scope, feature identity, validated plan, task counts, regular human inbox, actual assignments, remediation usage, pending operation, blockers, local verification and separate publication status/URL. Distinguish recorded vs live verified facts and yielded vs actual live execution. Never claim these instructions mechanically enforce safety.
