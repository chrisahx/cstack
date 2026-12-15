---
name: factory-build-task
description: Dispatch and implement one approved factory task in an isolated Git worktree, producing a verified local candidate commit for human review. Use when a task is dependency-ready, a builder must be assigned, a builder report must be validated, or a candidate needs revision after feedback.
---

# Factory Build Task

Plan deeply. Build incrementally. Make every change understandable and verifiable.

This skill covers preparation, delegation, implementation, candidate verification and revision for one task. It does not approve plans or candidates, conduct independent review, integrate changes, push branches or clean up worktrees. The human owns acceptance; the orchestrator owns coordination and state; the builder owns implementation.

## 1. Establish the role and contract

The primary Pi session is the orchestrator. Use `factory-builder` with fresh context for implementation; do not silently implement the task yourself if delegation is unavailable. Read the installed `factory-persistent-state` skill and its `references/factory-contract.md` before factory state mutations. Use its existing schema, operation protocol and status names. Load only relevant artifacts and use `factory-protect-context` for context-heavy investigation.

The builder receives [builder execution instructions](references/builder-execution.md) and a completed [handoff template](assets/HANDOFF.md), together with the approved task specification and applicable decisions. The existing builder agent definition remains authoritative for its permissions and report format. Because that agent may not inherit skills, explicitly include the required instructions and task contents in the handoff or provide verified readable absolute paths and instruct the agent to read them. Do not rely on an implicit skill load. Supply verified readable absolute paths to both mandatory `tdd` and `codehealth` skills and explicitly require reading them before implementation, even on revisions. Include the approved task's complete behavioral test specification or an accessible exact reference; if missing, return to planning rather than asking the builder to invent approved expectations. Use the actual installed subagent tool interface, not assumed parameters or commands.

## 2. Verify readiness (orchestrator)

- Reload and reconcile the canonical workflow state. Confirm single-writer ownership and resolve any ambiguous `pending_operation` before another consequential action. Check for an existing live or uncertain builder run for this task; never dispatch a duplicate merely because a session was closed.
- Verify current plan approval, immutable manifest and referenced artifact hashes, task ID, approved plan version, task spec hash and relevant decision versions. A draft or stale approval is not authorization.
- Verify the canonical feature branch exists, its actual current tip, and that every declared dependency is `integrated` with its recorded integrated commit present in that branch's ancestry. Never substitute the main branch or an unintegrated candidate for the intended base.
- Check concurrent builders and pending candidates for shared interfaces, files, schemas, fixtures, generated artifacts, external resources and scheduling exclusions. If independence is uncertain, serialize or block. Only mark an eligible task `ready` using the existing state contract.
- Resolve consequential missing requirements through the orchestrator/human. Do not fill gaps by changing the approved plan. If the task is not ready, report why and stop for that task. Feature-branch creation belongs to the orchestration workflow, not this skill.

## 3. Prepare the isolated workspace (orchestrator)

Use [worktree and candidate checks](references/worktree-checks.md). Choose a unique, path-safe task branch and absolute worktree path within an authorized workspace. Record the exact feature tip as `base_commit`. Inspect existing paths, refs and registered worktrees; never reuse an ambiguous or occupied path or reset a branch to make it fit. Do not copy secrets or untracked files from the primary checkout. A dirty primary checkout is not the committed starting snapshot; stop if its changes are relevant or ownership is uncertain. Do not discard any existing work.

Checkpoint worktree creation intent with the existing `pending_operation` protocol before creating resources. Verify the resulting worktree registration, repository identity, branch, HEAD and clean starting state. Checkpoint the outcome and task assignment. If resource creation partially fails, preserve and reconcile it; do not blindly retry or remove it. Worktree isolation is Git isolation, not a process or filesystem sandbox. Shared services, credentials and external effects require their own safeguards.

## 4. Dispatch the builder (orchestrator)

Fill the handoff with the task ID, objective, scope, approved plan/spec identity, relevant decision contents, verification requirements, dependency evidence, absolute worktree path, task branch and full base object ID. Include only relevant context. Verify that every referenced artifact is accessible from the receiving agent; pass the task text directly if needed. Do not expose secrets or unrelated transcripts. Describe intent and constraints rather than prescribing ordinary implementation choices.

Checkpoint dispatch intent before launch, including a unique operation ID and assignment identity. Use the real tool interface with the assigned worktree as working directory and fresh context. If the harness cannot supply or reliably respect that working directory, stop rather than launch in the primary checkout. Verify acknowledged launch and record actual run ID when available; distinguish launch from completion. Mark `building` only with a verified assignment and dispatched or reconciled run. Do not invent IDs. Serialize consequential launch operations, not the execution of independent builders. If launch outcome is ambiguous, reconcile before retrying. Do not clear an unresolved operation to make room for more launches.

## 5. Implement and verify (builder)

Follow the existing `factory-builder` role and [builder execution instructions](references/builder-execution.md). Verify the assigned repository, worktree, branch, base and initial changes before writing. Implement one cohesive task, including necessary tests and documentation. Use sound engineering judgment within approved intent; escalate scope, contract, architecture, dependency or material risk changes. Do not edit central state, other worktrees or harness configuration; do not spawn agents, integrate or push.

Use the standalone `tdd` skill to implement behavioral changes incrementally through observed red-green-refactor cycles against the approved test cases. Map every required case ID to test locations and results; report additional cases, already-satisfied behavior, post-implementation coverage, and any authorized deviations honestly. Keep CodeHealth refactoring behavior-preserving with affected tests green. Do not waive required evidence yourself.

Inspect the full diff and stage only intended changes. Run the required repository-supported checks, including negative paths and relevant regressions. Record exact commands, outcomes, skips and failures. Produce one logical local candidate commit where practical, and report full base/candidate IDs and the actual range if multiple commits are necessary. Never rewrite a previously reviewed commit without explicit authorization. A ready report requires a clean worktree, committed intended changes and passing required checks or a documented human-authorized exception for the exact candidate. Stop after the report.

## 6. Verify and checkpoint the candidate (orchestrator)

Treat the builder's report as evidence to check, not authorization or a state mutation. Confirm run/assignment identity and approved plan/spec are still current. Ensure no builder is still modifying the candidate. Verify registered worktree, branch, HEAD, base ancestry, full base-to-candidate diff, scope, cleanliness, and relevant check evidence using the reference. Review actual changes and compare to acceptance criteria; do not claim independent review or execution of tests you did not run. Check required-case-to-test coverage and supplied TDD evidence (focused red/green commands, observed failure reasons, regression checks, and explicit limitations). Final passing tests or a diff do not prove test-first order; never reconstruct missing history or ask a builder to fabricate it. Missing required evidence needs clarification or an explicit human-authorized deviation, not an automatic readiness claim. If report evidence is missing or stale, request clarification or targeted verification before advancing. Never treat a clean worktree or successful commit alone as completion.

Persist an immutable revision-specific report, verification evidence and enough candidate identity to reproduce the diff under `evidence/`. Reference these from canonical state. Record `candidate_commit`, `verification` and actual assignment identifiers; clear stale `human_approval` and `agent_review` pointers without deleting history. For a verified `READY_FOR_REVIEW` candidate, transition `building -> human_review` through `factory-persistent-state`. If `BLOCKED` or `INCOMPLETE`, preserve worktree and progress, record the observed reason and either continue the same task safely or transition to `blocked` when necessary. Do not mark the task integrated, unlock dependents, or clean up resources.

Present the review inbox: task ID, objective, absolute worktree path, base and candidate IDs, diff summary, relevant changed files, acceptance evidence, checks, skips and remaining concerns. Provide a reproducible way to inspect the actual diff; never ask for approval of only a summary. Stop this task at human review. Other independent tasks may continue through the orchestrator, if safe.

## 7. Revise a candidate

For human feedback or blocking independent review findings, verify current state, plan and candidate identity. Preserve original commits, reports and approval evidence. If the change is outside approved scope, route to `factory-deep-plan` rather than expanding the task. Reconcile live runs and existing human edits before assigning a revision. Treat changed code or changed approved task identity as invalidating previous approvals; clear current approval pointers before further work and preserve historic evidence.

Return the task to `building` through the state contract. Reuse its worktree and branch only after verifying ownership, expected HEAD and all local changes. Explicitly identify any human edits that must be preserved; do not overwrite, stash, reset or silently commit unknown changes. Send a self-contained revision handoff identifying the original base, previous candidate, actual starting HEAD, requested feedback and required re-verification. The builder may create follow-up local commits; do not rewrite reviewed history. Verify the complete revised base-to-tip patch, not just the latest fix. Every changed candidate returns to `human_review`, then a fresh independent review after human acceptance. This skill never transfers approvals to a new candidate.

## Return contract

Return task ID, status, plan/spec identity, worktree and branch, full base/candidate IDs if established, report and verification evidence references, actual checks and limitations, current state revision and next safe action. If blocked, identify the unresolved condition and what is needed to continue. Only the orchestrator checkpoints state; the builder returns the existing READY_FOR_REVIEW / BLOCKED / INCOMPLETE report. Do not invent a successful launch, commit, test, approval or integration.
