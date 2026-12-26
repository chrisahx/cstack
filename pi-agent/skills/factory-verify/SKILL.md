---
name: factory-verify
description: Verify factory task snapshots, integration commits and the final feature against requirements. Run checks, exercise real user flows, and capture revision-bound evidence and screenshots before readiness or completion.
---

# Factory Verify

Prove the completed work works; do not infer success from code inspection or an agent's report. This skill produces verification evidence, not independent review, acceptance, integration or publication authority.

## Ownership and scope

Builders verify their assigned uncommitted changes and return evidence in the existing builder report or authorized scratch artifacts. The orchestrator validates that evidence, performs targeted checks when needed, and owns integration and final feature verification. The orchestrator is the sole writer of canonical factory state. A read-only researcher or reviewer cannot execute this skill's runtime checks; supply factual evidence to those roles without expanding their permissions. Missing tools or runtime access block affected required checks, not permission to install tools or invent a verifier agent.

## Verify the exact content

1. Read the original requirements, current validated task/plan, acceptance criteria and required case IDs. Identify the exact repository, worktree, full HEAD and tested content (including intended uncommitted changes or snapshot tree). Select checks demonstrating the requested behavior, including relevant failure paths and regressions. For non-behavioral work, use appropriate validation rather than inventing a user flow.
2. Run the project's relevant tests and required checks. Record exact commands, exit codes and observed results, mapping evidence to criteria/case IDs. Missing tooling, skipped checks and unavailable services are limitations, not passes. Preserve any explicit human-authorized exception for the exact check/content; an exception is not a pass and does not prove an unverified criterion.
3. For UI changes, start the project using its documented workflow, navigate to the feature, and exercise the real user flow. Check resulting behavior, not merely that the page loads. Capture screenshots showing the working result and identify the scenario and tested content. For non-UI work, exercise the relevant API, CLI or integration when applicable. Use safe local/test data and isolated resources; do not affect production or other tasks' services. Do not silently substitute a mock or screenshot for required runtime checks.
4. Save concise evidence: plan/task identity, tested revision/tree and uncommitted-change identity, criteria/scenario results, commands/results, failures/skips/exceptions, and screenshot/artifact paths. Exclude secrets and private data from logs and images. Recheck HEAD/content after verification; later edits invalidate affected evidence. Preserve needed artifacts outside disposable worktrees before cleanup. Stop only processes you started.

## Return evidence through the existing gates

- **Task:** Return evidence in the builder's existing Verification section. The orchestrator persists immutable artifacts under the canonical workflow's `evidence/` and references them from task `verification`, binding them to the exact snapshot/tree or candidate. Carry pre-commit results only with proven content equivalence; check commit-dependent behavior against the actual commit. A verification PASS is not READY_FOR_REVIEW by itself and never replaces the regular human or darkmode autonomous gate or fresh independent review.
- **Integration:** Verify required combined-code checks on the scratch integration commit through `factory-integrate-task`. Keep this evidence distinct from builder verification and tied to the actual resulting commit. Do not change product code while verifying integration.
- **Feature:** After all required tasks integrate, exercise feature-level acceptance and combined/end-to-end checks at the exact final feature tip. Task evidence alone is insufficient. The orchestrator persists immutable evidence and records `feature_verification` through `factory-persistent-state`; this skill adds no lifecycle statuses or schema fields.
- **Failures:** Report FAIL for observed defects or failed checks, BLOCKED for missing evidence/capabilities or unresolved safety/intent. Builders may fix within their approved task and rerun affected checks. Orchestrator remediation goes through `factory-build-task` (or replanning for material changes), not direct product edits. Changed candidates repeat verification and all applicable gates/review; darkmode corrective assignments retain the shared remediation budget. Never waive a required check yourself.
- **Publication:** Return results and screenshots to `factory-publish-feature`; only its authorized orchestrator flow uploads artifacts or creates the PR. Include verification results and applicable screenshots in the GitHub PR (or the selected supported provider). Embed screenshots using reviewer-accessible uploaded URLs, not local paths. If uploading or PR access is unavailable, preserve files and report attachment as blocked; never claim they were attached. Missing publication attachments do not retroactively invalidate passing local verification; delivery remains separate.

## Return contract

Finish with **PASS**, **FAIL**, or **BLOCKED**, the tested content identity, criteria/case coverage, checks actually run and observed outcomes, evidence links/paths, and every unverified criterion or exception. PASS requires current passing evidence for every required criterion; an exception remains an explicit limitation subject to the calling workflow's policy, never a fabricated PASS. Preserve the builder's existing READY_FOR_REVIEW / BLOCKED / INCOMPLETE status contract. Claim workflow completion only through the orchestrator's existing feature completion gate.
