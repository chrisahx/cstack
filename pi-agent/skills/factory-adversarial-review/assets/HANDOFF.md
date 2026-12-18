# Independent review assignment — <task ID>

Review operation: <unique operation ID>
Workflow: <workflow ID>

## Planned intent (orchestrator-validated)
- Plan version and manifest SHA-256: <actual identity>
- Task specification SHA-256: <actual identity>
- Task specification: <full text or verified readable absolute path>
- Acceptance criteria: <exact criteria or precise reference in supplied spec>
- Behavioral test specification: <exact validated task cases and stable IDs, or precise accessible task reference; include justified non-behavioral validation>
- Relevant architectural decisions, constraints and repository instructions: <contents or accessible references>

## Candidate evidence
- Base commit: <full Git object ID>
- Candidate commit: <full Git object ID>
- Absolute stable candidate snapshot: <path>
- Complete base-to-candidate diff: <verified readable absolute path or full contents>
- Diff SHA-256: <digest>
- Relevant baseline source or additional artifacts: <if required>

## Verification evidence
<Required-case-to-test mapping, observed TDD red/green commands and failure reasons, regression/refactor checks, already-satisfied or post-implementation cases, and applicability limits. Actual commands, results, tested identity, relevant logs, skips and exceptions. Distinguish reported checks from independently reproduced checks. Include known limitations without suggesting a verdict.>

## Assignment
Read the supplied review methodology and applicable repository instructions. Independently evaluate the complete candidate against the approved intent. Inspect surrounding code and tests. Identify concrete blocking defects, evidence gaps and optional improvements. Return the existing factory-reviewer report (PASS, FAIL or BLOCKED) with exact reviewed identity, findings, acceptance assessment and limitations. Do not edit files, run shell commands, update central state, spawn agents or integrate. If artifacts or essential evidence are unavailable, report the limitation instead of guessing. Stop after the report.
