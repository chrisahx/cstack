# Independent review methodology

Use with the existing `factory-reviewer` role. This is a read-only assignment, not a second implementation pass. Review the full candidate range, including tests and supporting changes. Do not execute shell commands or modify artifacts. Start from the approved task, not the implementation summary.

## Review sequence

1. Establish the reviewed identity and whether supplied artifacts are complete and consistent. Identify any limitations in your access to Git, snapshot or verification evidence.
2. Translate the approved objective and each acceptance criterion into observable behavior. Identify invariants and out-of-scope contracts that must survive.
3. Read the complete patch and trace changed behavior through callers, state transitions, data boundaries and tests. Read surrounding candidate source as necessary; use baseline evidence when assessing a regression. If a complete patch cannot be inspected, do not claim a complete review.
4. Seek concrete counterexamples. Consider ordinary success paths as well as invalid input, failures, retries, permissions, partial operations, concurrency, cancellation, migrations, backwards compatibility and resource lifetimes when relevant. Do not turn unrelated repository defects into blockers unless the candidate causes or materially worsens them or they defeat the task.
5. Challenge the test evidence. Do assertions demonstrate the promised behavior? Are negative paths and important regressions covered? Could a test pass with the implementation broken? Are skips, configuration differences or missing integration checks material? Do not infer success from the existence of tests.
   Trace every required behavioral test-case ID to concrete tests and observed results, checking that assertions demonstrate the specified preconditions, action, outcome and relevant side effects. Evaluate supplied TDD red/green commands, failure reasons, regression evidence, already-satisfied or post-implementation cases, and authorized deviations. A final diff or passing suite cannot prove development order; disclose that limitation and do not invent missing history. Distinguish sufficient behavioral coverage from evidence of test-first practice. Missing mandatory process evidence needs resolution or a valid human-authorized deviation; an exception cannot establish an unverified required acceptance criterion. Additional useful in-scope cases are welcome, but silently removed/weakened required expectations are not.
6. Evaluate simplicity, scope, repository conventions and architecture. Prefer specific consequential findings; distinguish mandatory constraints from preferences. Do not require a different design merely because you prefer it.
7. Write a verdict and criterion-by-criterion assessment with evidence. Stop after the report.

## Finding quality

Each finding should describe a specific defect or evidence gap with a location (file and line or symbol), triggering condition, reasoning/evidence, impact, severity, blocking disposition, and a practical remediation or verification suggestion. Mark uncertainty explicitly. Prefer a small number of substantiated findings over a large list of possibilities. Do not demand proof of impossible exhaustive correctness.

Severity guidance:
- critical: serious security/privacy breach, destructive data loss or system-wide failure.
- high: broken important behavior, significant regression or substantial security/correctness risk.
- medium: meaningful defect in a narrower supported scenario or a consequential verification gap.
- low: minor issue, maintainability concern or optional improvement.

Severity is not identical to blocking disposition. A low-severity violation of a required acceptance criterion may block; a speculative high-impact concern is not a confirmed defect. Explain the disposition. Optional suggestions should not prevent a PASS.

## Verdict

PASS: no substantiated blocking findings; every required acceptance criterion has sufficient evidence for the review scope. Residual risk and non-blocking suggestions may remain.

FAIL: one or more actionable, substantiated blocking findings. Include the observed behavior or reasoning that supports each. Do not use FAIL merely because an alternative design exists.

BLOCKED: essential artifacts, evidence, access or identity are missing/inconsistent, or required criteria cannot be verified. Report exactly what would unblock the review. If there are also substantiated blocking defects, report FAIL with the evidence gaps explicitly recorded; the orchestrator must resolve both before approval.

An authorized test exception is evidence of a human decision, not a passing test or proof of behavior. It cannot convert an otherwise unverified required criterion into a verified one. If the acceptance contract itself must change, return to planning.

## Independence

Do not defer to a human approval or prior model verdict. If you receive opinions from other reviewers, treat them only as hypotheses and verify independently. Do not change the implementation. A candidate change always requires new review. Your report applies only to the supplied and inspected identity, subject to the explicitly stated limitations of read-only tools.
