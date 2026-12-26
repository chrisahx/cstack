---
name: verify
description: Verify completed work against the original requirements before declaring it done. Run relevant tests, exercise the actual feature, and capture evidence like screenshots
---

# Verify

Prove the completed task works; do not infer success from code inspection or an agent's report.

1. Read the original requirements and acceptance criteria. Identify the exact checkout/content being verified and the smallest checks that demonstrate the requested behavior, including relevant failure paths and regressions.
2. Run the project's relevant tests and required checks. Record exact commands and observed results. Missing tooling, skipped checks, and unavailable services are limitations, not passes.
3. For UI changes, start the project using its documented workflow, navigate to the feature, and exercise the real user flow. Check the resulting behavior, not merely that the page loads. Capture screenshots showing the working result. For non-UI work, exercise the relevant API, CLI, or integration when applicable. Use safe local/test data; do not affect production.
4. Save concise evidence: tested revision (and any uncommitted changes), commands/results, exercised scenarios, and screenshot/artifact paths. Exclude secrets and private data. If anything fails, report it, fix within scope, and rerun affected checks; changes invalidate earlier evidence for affected behavior. Stop only processes you started.
5. With factory workflows, return evidence to the orchestrator using the existing evidence/state contract; do not bypass review, approval, or publication gates. Include verification results and screenshots in the GitHub PR through the authorized publication flow. Embed screenshots using reviewer-accessible uploaded URLs—not local paths. If uploading or PR access is unavailable, preserve the files and report attachment as blocked; never claim they were attached.

Finish with **PASS**, **FAIL**, or **BLOCKED**, the checks actually run, evidence links/paths, and any unverified criteria. Claim completion only when every required criterion has current passing evidence.
