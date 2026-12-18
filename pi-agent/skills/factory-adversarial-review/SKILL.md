---
name: factory-adversarial-review
description: Coordinate fresh independent review of a factory candidate after its regular human or darkmode autonomous gate. Verify exact mode-specific authority and Git identities, delegate to a read-only factory-reviewer, and persist the verdict without modifying or integrating code.
---

# Factory Adversarial Review

Challenge the implementation against the approved intent, not the builder's confidence. Find material defects, regressions, missing verification, and architectural drift. A review without findings is valid when supported by evidence. Do not invent findings or demand unrelated improvements.

This skill is orchestrator-facing. `factory-reviewer` performs the independent review; the orchestrator verifies its inputs and owns the resulting state transition. The builder owns remediation. The human owns acceptance. Integration belongs to the separate `factory-integrate-task` skill.

## 1. Establish eligibility

Read `factory-persistent-state` and its factory contract before changing state. Reconcile the canonical workflow, acquire single-writer ownership under that protocol, and resolve ambiguous pending operations. Use existing state names and fields; do not create a second lifecycle or approval authority.

- Verify the current orchestrator-validated plan manifest and validation evidence, referenced artifact hashes, task specification, applicable decision contents, task dependencies and any reconciliation of unchanged tasks after replanning.
- Require task agent_review and verify immutable execution_mode and actual execution_authority. In regular mode require genuine human_approval of the exact previously presented snapshot and durable candidate-tree equality mapping; autonomous_gate must be null. A review request, silence, tests or builder report is not human acceptance.
- In darkmode require human_approval null and a complete current autonomous_gate bound to execution authority, task/plan manifest/spec/base/snapshot/candidate/tree and applicable verification. Verify actual Git/content and provenance, not a stored label. Autonomous readiness is not independent approval.
- If still building/human_review, return to factory-build-task/references/review-snapshot.md for the selected mode-specific gate, orchestrator commit, exact-tree verification and transition. This skill does not commit, bypass regular acceptance or manufacture it. Missing/conflicting gate or mode blocks.
- Verify full Git object IDs, repository and worktree registration, task branch, candidate HEAD, base ancestry, clean worktree, and exact base-to-candidate patch. Check the builder's completion and verification evidence. Do not launch while another agent or human is actively changing the candidate.
- If identity, authorization or evidence is missing, stop for this task and record the reason. Never approve a different candidate, silently refresh the diff to HEAD, or bypass the human gate. If code or reviewed intent changes, invalidate current approvals and return through the appropriate planning/build/human review gates.

## 2. Prepare a neutral review packet

Use [review handoff](assets/HANDOFF.md) and [review methodology](references/review-methodology.md). Include the exact approved task and acceptance criteria, applicable decision contents and repository constraints, full base and candidate IDs, an accessible stable candidate snapshot, and a complete Git diff for that range. Include actual verification commands, results, skips and authorized exceptions. Use absolute verified paths for files outside the review worktree; never assume the reviewer can read them. If a necessary artifact is inaccessible, stop or deliver it through a supported mechanism without truncating material evidence.

Record the diff artifact and its digest, snapshot location, and task/plan identity. Prefer a verified clean task worktree with no active writer; if stability cannot be maintained, use a separately managed immutable checkout or equivalent verified snapshot. Check identity and cleanliness again when the report returns. The reviewer has read-only file tools, not Bash: provide evidence it cannot gather itself. See [evidence checks](references/evidence-checks.md).

Do not include the execution mode, human/autonomous gate opinions, human's approval, builder's confidence, previous reviewer verdict, or preferred conclusion in the reviewer handoff. Provide the requirements and factual evidence necessary to evaluate the candidate; do not conceal known limitations or relevant defects. The selected mode-specific gate is an orchestrator precondition, not evidence of correctness for the reviewer.

## 3. Dispatch the independent reviewer

Use `factory-reviewer` with fresh context through the actual installed Pi subagent interface. Set the working directory to the verified candidate snapshot if supported; otherwise provide a verified accessible snapshot and require the reviewer to use it exclusively as candidate source. Do not silently substitute the primary checkout. Explicitly supply the methodology and handoff, or verified readable absolute paths and instructions to read them: `inheritSkills: false` means the reviewer does not automatically inherit this skill.

Checkpoint dispatch intent using the `pending_operation` protocol before launching. Record actual run identity if supplied and reconcile ambiguous launch outcomes before retrying. Do not launch duplicate reviews of the same identity merely because a session was closed. A fresh reviewer must not have been the builder of this candidate. No agent may edit source, execute shell commands, update central state, spawn further agents, or integrate under this review assignment.

## 4. Review the implementation (reviewer)

Follow the existing `factory-reviewer` agent contract and the review methodology. Read the approved intent and full patch; inspect affected source, callers, contracts and tests. Evaluate acceptance criteria, correctness, error and boundary paths, security/privacy, concurrency, compatibility, resource use and maintainability as relevant. Challenge verification coverage and the assumptions that matter for this specific change. Avoid generic checklist theater.

For every finding, identify severity, blocking disposition, precise location, evidence, triggering condition, consequence and actionable remediation or verification. Distinguish observed facts from inferences. Distinguish supplied test evidence from checks personally performed; read-only review does not execute tests or independently authenticate Git IDs. If a necessary criterion cannot be verified with the available evidence, report BLOCKED rather than inventing certainty. Report PASS only with sufficient evidence and no substantiated blockers. See the [report template](assets/REVIEW.md).

## 5. Validate and persist the report (orchestrator)

Confirm the report came from the assigned review and matches the exact task, plan/spec and base/candidate identity. Verify the plan validation, mode-specific human_approval/autonomous_gate and snapshot-to-commit mapping, actual authority, diff digest, snapshot HEAD, repository identity and cleanliness again. Ensure the reviewed evidence is current and the reviewer considered the full patch. If identity or snapshot stability cannot be established, retain the report as historical evidence only and do not accept its verdict.

Evaluate the report for completeness and consistency. PASS with blocking findings or unverified required acceptance criteria is not a valid PASS. Do not change FAIL to PASS, silently dismiss a blocking finding, or count an orchestrator's own review as independent. Resolve factual disputes with targeted evidence and a fresh independent review if necessary. Preserve actual limitations and distinguish reported checks from independently reproduced checks.

Persist an immutable revision-specific review report and evidence under the workflow's `evidence/` directory; optionally index it from `reviews/<task-id>.md`. Use canonical `agent_review` with the identity fields, verdict, timestamp, reviewer run ID if available and report reference required by the state contract. Only the orchestrator updates central state. Preserve superseded evidence even when current approval pointers are cleared.

## 6. Route the verdict

- **PASS:** With valid current mode-specific gate, sufficient evidence and matching identity, transition `agent_review -> approved`. Report non-blocking findings and residual risks. Return control to the orchestrator; do not integrate, push, clean up or unlock dependencies here.
- **FAIL:** Persist the report and actionable blocking findings. For in-scope remediation, use `factory-build-task` revision flow: preserve history, clear current candidate approvals before modification, return to `building`, and supply the builder with precise findings. Architecture/scope changes go to `factory-deep-plan` and renewed orchestrator plan validation (not a human plan-approval gate). If remediation cannot proceed safely, mark `blocked`. Every revised candidate repeats its gate (human review in regular mode, autonomous_gate in darkmode) before fresh independent review of its full base-to-tip patch. Darkmode remediation uses the shared durable budget: increment before assignment, block at the limit, never reset on resume/replan. Do not allow the reviewer to fix code.
- **BLOCKED:** Record the missing or contradictory evidence and transition to `blocked` where necessary. Request targeted checks, artifacts or a decision. If the exact candidate and approved intent remain unchanged, preserve the valid selected gate and reconcile back to the last verified safe gate before re-review. BLOCKED is not FAIL and does not authorize blind retries, waived tests or guessed fixes. Any candidate or reviewed contract change invalidates approvals. Never mark blocked work approved merely because the remaining checks are inconvenient.

## Return contract

Return task ID, exact plan/spec and base/candidate identity, reviewer verdict, blocking and non-blocking findings, acceptance criteria assessment, test evidence and limitations, immutable report reference, current task status and state revision, and next safe action. A reviewer returns only its report; the orchestrator returns the state outcome. Stop this task at the appropriate gate. Other independent tasks may continue through the orchestrator.
