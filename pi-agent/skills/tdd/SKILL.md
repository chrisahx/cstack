---
name: tdd
description: Use when implementing or changing software behavior, including bug fixes and factory builder assignments. Develop incrementally through observed red-green-refactor cycles, map behavioral test cases to executable tests, and report actual evidence and justified limitations. Standalone and language-independent; uses repository-supported test infrastructure.
---

# Test-driven development

Specify behavior, observe a meaningful failure, implement it, then improve the design with tests green. This skill is standalone: it does not require the software factory, CodeHealth, a particular language, or a particular test framework. It does not grant authorization to implement, install tooling, change scope, or waive required checks.

## 1. Establish the contract and baseline

Read applicable repository instructions, the requested behavior, acceptance criteria, and any supplied behavioral test specification before implementation. Discover existing tests, frameworks, repository-supported commands, and safe test resources. Run a relevant baseline where practical; distinguish pre-existing failures from regressions. For a new project, disclose that no runnable pre-change baseline exists.

Use a supplied test specification as the required behavioral contract. Outside the factory, make a proportionate test list from the request before changing behavior. Each case needs a stable ID, linked requirement/criterion, preconditions/input, action, and observable expected outcome. Consider success, failure, boundaries, and regressions where relevant; do not claim exhaustive coverage of every possible case. See [the evidence template](assets/REPORT.md) for a compact report.

Prefer assertions on public behavior, meaningful outputs, state changes, and required interactions over private structure. Choose unit, integration, or end-to-end coverage according to what can actually demonstrate the behavior; a mock-only test is not evidence that a real integration works. Use deterministic fixtures and isolated resources. Do not prescribe internal architecture merely to make tests convenient.

If required behavior or infrastructure is unclear, resolve it before guessing. Do not silently add dependencies, install tools, change shared environments, or replace repository test conventions. Missing required tooling or unsafe resources are blockers, not passing tests.

## 2. Work in small red-green-refactor cycles

Select one next case, or a small cohesive parameterized group. The specification may list every identified required case upfront; do not implement all production behavior before running the first failing test.

### Red — demonstrate the missing behavior

- Write the smallest focused test that distinguishes the promised behavior from the current behavior. For a bug fix, reproduce the defect first.
- Run the focused repository-supported test command before implementing the behavior. Observe the actual failure and record the command, exit result, test identity, and relevant failure reason.
- Confirm the failure is caused by the missing behavior. Fixture failures, unavailable services, syntax errors, or a test not being discovered are not a meaningful red result. An expected missing API compilation failure may be an initial signal, but once minimal API scaffolding allows execution, establish an assertion-level failure before adding behavioral implementation where feasible. Disclose compilation-only evidence rather than calling it an assertion failure.
- If the test unexpectedly passes, investigate assertions, discovery, fixtures, and existing behavior. Keep valid regression coverage and report the case as already satisfied; do not damage working code or weaken assertions to manufacture a red result.

### Green — satisfy the case

- Implement the smallest coherent in-scope change that satisfies the selected behavior and repository conventions. Avoid speculative behavior, unrelated refactoring, and test-specific production hacks.
- Run the focused test and relevant existing regression tests. Confirm the intended tests were discovered and actually passed; an exit code alone may not prove this.
- Fix regressions introduced by the change. Never delete, skip, weaken, or rewrite a required expectation merely to obtain green. Escalate contradictions in the approved contract.

### Refactor — preserve the behavior

- With tests green, improve names, responsibilities, duplication, and clarity only where useful and in scope. Refactoring is optional when no improvement is needed.
- Rerun affected tests after refactoring, then select the next case. Keep cycles small enough to diagnose failures.
- If CodeHealth also applies, run its analysis/refactoring loop according to its own eligibility and pass limit. Its refactors must preserve green tests. TDD does not replace CodeHealth, builds, correctness review, or broader verification.

## 3. Cover the complete change

Map every required test-case ID to concrete test file/symbols and observed results. One parameterized test may cover several cases; one case may require multiple test levels. Add useful in-scope cases discovered during implementation with new IDs and explain their purpose. Do not silently remove, renumber, weaken, or redefine approved cases. New requirements or changed expected behavior must return to the responsible human/orchestrator before implementation.

Run required task checks and relevant broader regression/build checks after the cycles. Review the full diff, including tests and supporting changes. Confirm final verification applies to the actual delivered content; reverify after later edits or hook-induced changes. Passing tests do not establish exhaustive correctness.

## 4. Applicability, revisions, and exceptions

- Documentation-only changes and generated-only changes usually have no new behavioral red-green cycle. Report why and run appropriate validation. Configuration, migrations, UI, and infrastructure changes are not automatically exempt; use suitable behavioral or integration checks when available.
- Existing behavior or already implemented revisions may start green. Report existing coverage or tests added after implementation honestly. Drive newly changed behavior through fresh cycles; do not undo correct implementation just to fabricate test-first history.
- Behavior-preserving refactoring may rely on existing green coverage, adding characterization tests before risky changes as needed. Do not claim those tests demonstrated missing behavior.
- If meaningful automation is infeasible, identify the exact limitation, affected cases, proposed manual/alternative verification, and residual risk. Seek explicit authorization for a deviation from required TDD/checks; do not self-waive it. Unresolved required evidence prevents readiness under the calling workflow.
- A test/check exception is not a passing result and cannot establish an unverified acceptance criterion. Changing a required behavioral contract needs the applicable approval process.

## 5. Report evidence honestly

Use the evidence template as a compact outline, or include equivalent sections in the caller's report. Record case IDs, test locations, focused red/green commands and actual outcomes, relevant failure reasons, regression checks, refactoring verification, added cases, exceptions, and missing evidence. Group cases sharing a cycle without obscuring any required case. Keep a concise contemporaneous record as cycles run; preserve material output in authorized artifacts if useful, not secrets or raw transcripts. Factory builders return evidence to the orchestrator or use assigned scratch locations; they never write central factory state.

Report separately: test-first cycles, already-satisfied behavior, tests added after implementation, non-applicable work, and blocked/not-run checks. Never reconstruct or invent an unobserved red result. A final diff or passing suite alone cannot prove development order; label reported evidence and its limitations accordingly. Follow the caller's readiness and approval gates.
