# Builder assignment — <task ID>

Assignment operation: <unique operation ID>
Mode: <initial | revision>
Workflow: <workflow ID>

## Approved contract
- Plan version and manifest SHA-256: <actual identity>
- Task specification SHA-256: <actual identity>
- Task specification: <full contents or verified readable absolute path>
- Relevant decision contents and constraints: <include actual applicable text or accessible references>
- Integrated prerequisites: <task IDs and verified integrated commit IDs, or none>

## Workspace
- Absolute assigned worktree: <path>
- Assigned task branch: <branch>
- Original base commit: <full object ID>
- Expected starting HEAD: <full object ID; equal to base for initial assignment>
- Expected local changes: <clean, or explicitly identified human edits to preserve>
- Authorized scratch paths and relevant shared-resource restrictions: <if any>

## Objective and verification
<Concise objective, scope, acceptance criteria, required checks and known environment prerequisites; refer to the exact approved spec without changing it.>

## Behavioral test specification and skills
- Required cases: <exact approved task section or full contents, with stable case IDs, criterion links, preconditions/input, actions and expected outcomes; include non-behavioral validation rationale where applicable>
- Mandatory `tdd` skill: <verified readable absolute SKILL.md path; instruct the builder to read before implementation>
- Mandatory `codehealth` skill: <verified readable absolute SKILL.md path; instruct the builder to read before implementation>
- Evidence: <map every required case to test file/symbol and results; report actual red/green commands, failure reasons, regression/refactor checks and limitations in the builder report or authorized scratch artifact>

Preserve approved cases and expectations. Add useful in-scope cases with new IDs; escalate changed requirements. Do not invent red evidence for already-satisfied or non-behavioral work. Required exceptions need explicit human authorization through the orchestrator.

## Revision feedback (if applicable)
- Previous candidate: <full ID>
- Feedback and evidence: <actionable findings or human instructions>
- Preserve: <human changes and existing commits>
- Re-verify: <required checks including regressions across the complete base-to-tip patch>

## Instructions
Read the supplied builder execution instructions and applicable repository instructions. Use your engineering judgment within approved intent. Verify assignment before writing. Work only in the assigned worktree and authorized scratch locations. Return the existing factory-builder report with exact evidence and a local candidate commit when ready. Do not change central state, spawn agents, approve, push or integrate. Stop and report if blocked.
