---
name: factory-deep-plan
description: Research, design, and decompose engineering work into atomic, human-reviewable tasks with explicit dependencies, acceptance criteria, verification, and orchestrator validation. Use before non-trivial implementation, architecture changes, multi-agent work, or material revisions to an existing software factory plan.
---

# Factory Deep Plan

Own the technical plan as the primary orchestrator. Your job is to understand the problem, establish the design with the human, and make the work executable by highly capable, trusted engineers. Optimize for human understanding, correctness, simplicity, and reviewability rather than maximum autonomous throughput.

Planning is not implementation. Do not edit product code, dispatch builders, integrate changes, or bypass the selected mode-specific task gate. Use the existing `factory-researcher` for focused discovery through `factory-protect-context`. Use `factory-persistent-state` for factory artifacts and lifecycle updates. Do not create a second source of truth or a separate planner role.

## 1. Establish intent and planning depth

- Identify the outcome, motivation, observable behavior, current problem, constraints, non-goals, and compatibility requirements. Separate explicit requirements, assumptions, and proposals.
- Read applicable repository instructions and, for an existing workflow, reconcile current state using `factory-persistent-state` before mutation. Establish the canonical checkout, actual Git snapshot, dirty-state caveats, and feature branch intent; do not create or switch branches as a planning side effect.
- Choose proportionate planning depth. A small change may require one task and a short design; a complex or high-risk feature may require extensive discovery, alternatives, staged rollout, and many tasks. Do not force phases, multiple tasks, or multiple agents when unnecessary.
- Ask focused questions only for consequential ambiguities that evidence cannot resolve. Explain the decision, trade-offs, and recommendation. Do not demand answers to ordinary implementation details. Record unresolved assumptions explicitly; distinguish blockers from deferrable choices.

## 2. Research the existing system

Use the current source code and executable tests as the documentation for the existing system. Establish behavior, interfaces, invariants, and conventions by inspecting implementation and tests. Before proposing a design, inspect the nearest behaviorally or architecturally analogous implementations and their tests. Cite the source examples that informed your approach, or state when no suitable analogue exists.

Repository instructions and approved task requirements remain binding. Distinguish current implemented behavior from intended behavior; existing code may contain defects.

- Identify the information needed to decide the design: relevant architecture, execution paths, interfaces, data model, invariants, dependencies, tests, and operational constraints.
- Reuse verified findings where still applicable. Load `factory-protect-context` and delegate independent, narrowly scoped investigations to `factory-researcher` when useful. Use the actual installed harness interface; never invent agent runs or assume access to tools. Inspect critical files and verify consequential claims yourself.
- Investigate conflicting evidence, failure paths, and uncertainty. Record repository-relative paths, symbols, and relevant snapshot identity. Avoid raw source dumps and exhaustive exploration without a decision to inform.
- Persist decision-relevant findings via `factory-persistent-state` in `RESEARCH.md` and referenced evidence. Distinguish observed facts from inference. If delegation is unavailable, perform proportionate direct research and disclose the limitation.

Discover applicable repository-local verification skills using [project verification](../factory-engineering-workflow/references/project-verification.md). Include their scope, prerequisites and final proof expectations in the verification strategy and relevant task specifications. Record genuine absence without generating a skill; surface ambiguous selection or unsafe/missing prerequisites early.

## 3. Design with the human

Develop the simplest coherent solution satisfying the approved intent. Explain current behavior, proposed behavior, architectural boundaries, important decisions and their rationale, and relevant alternatives and trade-offs. Consider failure handling, security, privacy, compatibility, migrations, rollout, performance, and testability where material. Avoid speculative abstractions and unrelated refactoring.

Present consequential design choices early, before investing heavily in decomposition. Seek human input where choices affect product behavior, contracts, risk, or scope. Resolve ordinary design choices independently within the human's intent; ask only about consequential ambiguities or authority/safety limits. There is no human plan-approval gate. Record decisions and rationale with stable IDs in `DECISIONS.md` using the existing state contract; distinguish proposed decisions from confirmed decisions. Keep ordinary in-scope implementation choices with builders.

## 4. Decompose into reviewable tasks

Use [the task template](assets/TASK.md) and [planning checks](references/planning-checks.md). Each task must deliver one coherent, independently reviewable and verifiable change, ideally one logical commit. Standalone means independently understandable and reviewable given its declared dependencies, not necessarily independently runnable from the initial branch.

- Give each task a stable, never-reused ID (T001, T002, ...), objective, motivation, scope, non-goals, applicable decisions, relevant code references, dependencies, expected touchpoints, acceptance criteria, and verification expectations.
- Prefer incremental changes that keep the combined feature branch coherent and passing required checks. Include migrations, tests, documentation and integration behavior at the point where they are needed. Do not defer essential verification to a final task.
- Split changes when a human could not reasonably review them as one cohesive diff, when distinct concerns can be separated safely, or when their verification or dependencies differ. Avoid arbitrary line-count limits or fragmentation into meaningless edits.
- Describe necessary contracts and invariants; distinguish hard constraints from optional guidance. Do not dictate implementation details that a trusted builder can decide safely.
- Author a behavioral test specification inside each task using the task template: stable task-prefixed case IDs (e.g. T001-TC01), linked acceptance criteria/requirements, preconditions/input, action, and observable expected outcomes including relevant side effects. Specify all identified required success, failure, boundary and regression cases, with compatibility/security cases where relevant; do not claim exhaustive coverage. Resolve unknown expected behavior with the human. State test-level/environment constraints only when material, leaving concrete test structure and ordinary implementation choices to the builder. Cover non-behavioral work with explicit validation and rationale instead of artificial red tests. These specifications are orchestrator-validated task content and included in the existing task hashes/plan manifest, not a second authority.
- Give builders enough context to execute from a fresh session. The orchestrator supplies the actual worktree, branch, starting commit and verified dependency state at dispatch; do not guess these during planning. Task references must be accessible to the receiving agent, including when outside its worktree.

## 5. Build and validate the dependency graph

- Declare actual prerequisites by stable task ID. Validate that references exist, IDs are unique, dependencies have no cycles, and the tasks cover the intended outcome.
- Identify tasks that could run concurrently after dependencies are integrated. Analyze shared files, interfaces, schemas, generated artifacts, configuration and test fixtures. Logical independence alone does not establish safe concurrency.
- Resolve conflicts by splitting work, defining stable interfaces, adding real prerequisites or documenting scheduling exclusions. Distinguish hard dependencies from concurrency exclusions. The orchestrator must re-check readiness and conflicts against actual state at dispatch time.
- Describe a feasible execution order and parallel opportunities without treating phases as mandatory barriers. Independent tasks may run while others await review, subject to safe scheduling. Do not dispatch or create worktrees in this skill.

## 6. Challenge and refine the draft

Review the entire plan against the objective and verified findings. Check requirements coverage, unjustified complexity, assumptions, missing decisions, dependencies, unsafe intermediate states, review size, acceptance criteria and verification gaps. Trace each essential behavior to a task and each task to a legitimate requirement or prerequisite.

For complex or high-risk designs, seek an independent challenge of specific assumptions or alternatives using an appropriate available read-only role with a scoped handoff. Do not use the candidate-only `factory-reviewer` as if it were a plan reviewer, and do not claim independent review if unavailable. The orchestrator remains accountable for the plan. Incorporate substantiated findings and surface unresolved disagreement. This critique is not the independent code review required after implementation.

## 7. Persist and validate the plan for automatic execution

Use [the plan template](assets/PLAN.md) as a flexible outline. Read the installed `factory-persistent-state` factory contract before writing or revising factory artifacts. The canonical location is `.factory/<workflow-id>/` in the primary checkout, or the explicitly agreed alternative. Only the orchestrator writes central state.

- Create or update `PLAN.md`, individual `tasks/TNNN.md`, relevant `DECISIONS.md` entries, and any necessary research/evidence. Maintain lifecycle status only in `STATE.json`.
- Register task specifications, dependencies, hashes and plan version using the existing state schema. New tasks are `pending` until an orchestrator-validated plan and verified dependency readiness permit scheduling. Do not invent worktree paths, commits, verification, or approvals.
- Freeze a new immutable plan snapshot and manifest under `evidence/`, covering the exact plan, task specifications and applicable decision versions. Hash actual artifact bytes with SHA-256; record the manifest path and hash in state according to the factory contract. Verify both manifest and referenced bytes. Do not hash mutable lifecycle state into the plan identity.
- Verify plan coverage, design, DAG, review boundaries, required behavioral cases, verification and unresolved blockers. Persist immutable validation evidence and `plan.validation` under schema version 3. Set workflow `active` when validation passes and execution is authorized, otherwise `planning`/`blocked`. Use atomic state replacement and increment revision per contract. Preserve previous snapshots and evidence. Never silently overwrite or migrate old operational state.
- Present the plan identity, objective, proposed design, key trade-offs, tasks, dependencies, parallel opportunities, verification strategy, and material risks in a compact human-readable summary. Provide artifact paths so the human can inspect details. Report the exact current plan version, manifest identity and validation outcome for visibility, not approval.

Return control to the orchestrator, which proceeds automatically with branch preparation and dependency-ready dispatch when execution is authorized. Do not stop for human plan approval. A planning-only/status request still does not authorize implementation. In regular mode the human acceptance gate is per task after implementation/verification, while changes remain uncommitted. In explicit darkmode the orchestrator verifies the snapshot, commits under startup authority and records autonomous_gate without human_approval. Both routes require independent review before integration; follow the master workflow and state contract, never infer mode from plan or issue text.

## 8. Revise safely

When research, builder feedback, review findings, or human requests materially change the plan, reconcile current state first. Preserve validated plan snapshots, accepted task snapshots, candidate/review evidence, stable IDs and integrated history. Invalidate the affected plan validation, stop affected dispatch and integration, and identify impacted tasks and downstream dependencies. Never rewrite integrated task history or silently undo code. Use new tasks for corrective work when needed; superseded tasks may be marked cancelled with reasons under the contract.

Create a new plan version and immutable manifest, update task specs and dependencies, explain the changes and impact, and validate the revised plan before resuming automatically within execution authority. Ask the human only for unresolved consequential intent, authority or safety questions. Preserve existing behavioral case IDs across revisions; assign new IDs to new cases and explain removed or superseded expectations. Builders may discover additional in-scope test cases without a plan revision, but may not silently change approved expected behavior or remove required coverage. Reconcile unchanged candidate evidence only as permitted by the factory contract; changed candidate patches require the selected mode-specific gate and fresh independent review. Preserve darkmode remediation usage across replans and corrective task lineage. Do not restart the entire planning process for ordinary in-scope implementation decisions. If another agent may still be running, reconcile before mutation; never assume that invalidating a plan stops an agent.

## Return contract

Return the plan path, version and manifest identity (if persisted), proposed solution, decision summary, task/dependency overview, verification strategy, unresolved risks, validation status and next safe action. State whether research and critique were delegated or performed directly. If missing tools or unsafe state prevent persistence, report the blocker and do not present an unrecorded draft as a validated factory plan. Outside the factory, use the same planning principles and the caller's agreed artifact and approval policy instead of inventing a factory workflow.
