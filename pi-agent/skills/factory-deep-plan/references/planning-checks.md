# Planning checks

Use this reference when decomposing a non-trivial feature or challenging an existing draft. Apply proportionately; do not turn these questions into unnecessary documentation.

## Task sizing

A good task has a single coherent intent, a clear review boundary, acceptance evidence, and a safe integration point. One task should normally yield one logical commit, but a justified commit range can be handled by the existing builder and integration contracts. Split a task when it combines unrelated concerns or makes meaningful human review impractical. Combine tiny changes when separating them would break an invariant or make review harder.

Example: for durable background jobs, a task adding storage and its schema tests might precede a task implementing atomic claims; worker retry behavior may depend on the claim contract. A separate metrics task may run alongside worker work only if interfaces and likely touchpoints do not conflict. A test-only final task is not a substitute for testing each behavior when introduced. This example is illustrative, not a prescription for any repository.

## Graph checks

- Every ID is unique and stable; each prerequisite exists and is not cancelled.
- No self-dependency or cycle. A topological order covers every required task.
- Dependency edges describe prerequisites that must be verified integrated; concurrency exclusions describe unsafe overlap without inventing functional dependencies.
- Parallel work has stable interfaces and no known unsafe overlapping writes or shared resource conflicts.
- The complete graph covers the intended outcome, including integration and operational changes where required.
- Each intermediate integrated state preserves required invariants, or a staged compatibility mechanism is explicitly designed and verified.

## Acceptance and evidence checks

Prefer concrete behavior over vague claims such as “works correctly.” Identify preconditions, action, observable outcome and failure behavior where relevant. Check that the verification can distinguish correct from incorrect behavior. Use existing repository commands and conventions; do not invent commands, test results or available infrastructure. Identify unavailable environments and required human decisions rather than silently weakening criteria.

Before freezing the plan, verify each task's behavioral test specification: unique stable task-prefixed case IDs, criterion/requirement traceability, concrete preconditions/input, action, and observable expected outcome. Check required happy paths, failures, boundaries and regressions, plus compatibility/security where relevant. Every acceptance criterion needs cases or justified non-behavioral validation. Identify integration/environment needs and automation gaps without inventing infrastructure. Do not prescribe private implementation or promise exhaustive coverage. Missing expected behavior is a planning question, not a builder guess. Test specifications are part of the task bytes covered by the orchestrator-validated manifest.

## Critique questions

- What verified fact would falsify the proposed design? Which assumptions are still untested?
- Is there a simpler design meeting the same requirements? Are we adding abstractions without a current need?
- What behavior changes for existing callers, data, deployments or users?
- What happens on failure, interruption, retries or concurrent actions where relevant?
- Can a new builder understand each task without the original conversation? Can a human review it in isolation given its prerequisites?
- Are tests and acceptance criteria sufficient at each integration boundary and at feature completion?
- Which decisions are mandatory and which can the builder make independently?

## Validation checklist

Use the existing `factory-persistent-state` factory contract, not an alternative schema. Confirm the plan and task files, applicable decisions, immutable manifest and hashes; record the orchestrator's validation of coverage, design, DAG, review boundaries, required behavioral cases, verification and unresolved blockers. No human plan approval is required; proceed automatically within execution authority. Validation is not human task acceptance. Revisions preserve historical evidence, invalidate stale plan validation and affected task approvals, and reconcile before execution resumes. Builders leave tasks uncommitted in both modes. Regular candidates require explicit human acceptance; darkmode candidates require verified autonomous gating under startup authority. Both need fresh independent review. Replanning/replacement work cannot reset the originating darkmode remediation budget.
