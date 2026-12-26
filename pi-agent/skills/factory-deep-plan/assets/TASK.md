# TNNN — <One coherent outcome>

## Objective and motivation
What should become true, why it matters, and the requirement(s) it serves.

## Dependencies
- Integrated prerequisites by task ID, or none.
- Required contracts/invariants supplied by prerequisites.
- Concurrency exclusions or shared resources (if any; not necessarily dependencies).

## Context and decisions
- Relevant architectural decisions (IDs and concise implications).
- Relevant repository-relative files, symbols, tests, and accessible evidence references.
- Include enough context to work without the planning conversation.

## Scope
- Intended changes and required behavior.
- Explicit non-goals and boundaries.
- Likely touchpoints (guidance, not a rigid file allowlist unless explicitly required).

## Constraints and implementation guidance
- Required invariants, compatibility and interfaces.
- Optional suggestions, clearly distinguished from requirements.
- Leave ordinary implementation decisions to the builder.

## Acceptance criteria
- AC1: Observable success condition and relevant failure or boundary behavior.
- AC2: Another independently verifiable condition, if needed.

## Behavioral test specification
The orchestrator specifies all identified required behavioral cases before orchestrator plan validation. These cases are part of this validated task contract, not optional suggestions or a claim of exhaustive coverage. Specify observable behavior, not test method names, mocks, or private implementation. Consider success, failure, boundaries, compatibility, security, and regression cases where relevant; explain material exclusions or automation limitations.

| Case ID | Acceptance criterion / requirement | Preconditions and input | Action | Expected observable outcome (including relevant side effects) | Test level / environment constraints, if material |
| --- | --- | --- | --- | --- | --- |
| TNNN-TC01 | AC1 | ... | ... | ... | ... |

- Cover every acceptance criterion with cases or explicit non-behavioral validation and rationale. Resolve unknown expected outcomes before plan validation; record unavailable infrastructure rather than assuming it exists.
- Keep case IDs stable and never reuse them. Builders may add in-scope cases with new IDs, but must not remove or weaken required cases. Changed requirements/expectations return to planning and renewed orchestrator validation (no human plan-approval gate).
- For work with no applicable behavioral cases, state why and specify appropriate validation instead; do not manufacture tests.
- The builder chooses concrete test structure and reports case-to-test traceability and observed TDD evidence using the standalone `tdd` skill.

## Verification
- Required commands/checks, expected results, and what they establish; use repository-supported commands verified during research or state what must be confirmed at dispatch.
- Relevant regression tests, negative paths and combined-code checks where applicable.
- Manual checks or environment prerequisites, if required.
- `factory-verify`: applicable real UI/API/CLI user flow scenarios, observable outcomes, safe local/test resources and runtime prerequisites; screenshots for UI changes and other evidence artifacts. State justified non-applicability for non-behavioral work. Distinguish task checks from required combined/final feature checks.

## Review boundary and handoff
- Explain why the resulting diff is one cohesive reviewable change.
- Expected evidence: criteria results, mapping of every required test-case ID to concrete tests/results, observed TDD red/green and regression evidence (or explicit limitations/exceptions), checks, changed files, decisions/deviations, full base/starting HEAD and intended changes left uncommitted for human review, per factory-builder contract. Only the orchestrator commits after the selected gate: explicit regular task acceptance or verified darkmode readiness under startup authority. Both require exact snapshot equality and independent review; builders never commit.
- Escalation triggers: material scope/design/dependency changes, missing prerequisites or required evidence.

The orchestrator supplies the assigned worktree, task branch, verified starting commit, validated plan/spec identity and dependency state at dispatch. Do not put mutable lifecycle status or guessed Git identities in this specification.
