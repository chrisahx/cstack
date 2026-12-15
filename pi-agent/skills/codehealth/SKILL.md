---
name: codehealth
description: Use whenever writing or modifying C# code in any repository. Review eligible changes with the CodeHealth CLI and iteratively resolve actionable maintainability findings while preserving behavior. Uses a shared review loop with language-specific profiles; currently supports C# only.
---

# CodeHealth review loop

Use this standalone skill whenever writing or modifying code in a supported language, including new implementation, bug fixes, and refactoring. Apply it in any repository; it does not depend on a particular project template, architecture, or another skill.

Use CodeHealth to improve maintainability and cognitive complexity, not to prove correctness or optimize metrics at the expense of clarity. Follow repository instructions and the approved task scope. Preserve unrelated user changes.

## Language profiles

Load the relevant profile before implementation. Paths below are relative to this skill directory. Only listed languages are enabled; do not assume CLI support for others.

| Language | Profile |
| --- | --- |
| C# | [references/csharp.md](references/csharp.md) |

The shared workflow below governs all profiles. Each profile defines its file identification, analysis eligibility and exclusions, CLI invocation, result interpretation, and verification guidance. For mixed-language changes, run each supported language's eligible files together in a separate analysis invocation. Report unsupported languages as outside this skill's analysis coverage, not as clean.

## 1. Discover the repository and establish a baseline

- Identify the actual repository, changed/new files, applicable instructions, build configuration, and available tests. Do not assume directory layouts, solution/project names, architectural layers, framework versions, or test infrastructure.
- Read the applicable language profile and classify changed code by contents, not filenames alone. Using this skill does not mean running analysis on excluded files.
- Discover and run relevant repository-supported build and existing test commands before implementation where practical. Record pre-existing failures. If no tests exist, say so rather than claiming a passing test suite. For new projects, run available checks once a runnable baseline exists and disclose the lack of a pre-change baseline.
- Do not install CodeHealth or other dependencies, alter tooling configuration, or rewrite template placeholders merely to make analysis run without authorization. If required tooling or checks are unavailable, report the blocker.

## 2. Implement and verify

Write the simplest complete in-scope solution consistent with repository conventions. Include relevant tests and documentation. Run the relevant build, tests, and other required checks after implementation. Distinguish pre-existing failures from regressions; never weaken tests to make checks pass.

Review all changed files for correctness even when excluded from CodeHealth. If no eligible files remain, skip analysis and explain the exclusions; the skill still applies to verification and reporting.

## 3. Analyze eligible changes

- Follow the profile's documented command using actual changed-file paths. Analyze eligible changed/new files together for each language so cross-file duplication is checked. Do not scan the whole repository by default.
- Compare against existing source only when useful, using the profile's supported comparison option and a relevant, bounded source directory.
- Read the structured results, not just the exit code. Check file coverage, findings, syntax diagnostics, measurement availability, and duplication according to the profile. Missing, unsupported, or incomplete measurements are not a clean pass.
- If execution fails or output cannot be interpreted reliably, resolve or report the error. Never treat absent results as success or invent CLI options/output fields.

## 4. Triage and iterate

1. Validate findings against the source. Fix actionable issues within the task's scope using meaningful responsibilities, cohesive abstractions, and existing conventions. Tool suggestions are conditional, not commands.
2. Make a small behavior-preserving refactor, then rebuild, run affected tests, and analyze the same scope again, including newly extracted eligible files. Revert only your own refactor if it introduces regressions or worsens clarity; preserve unrelated changes.
3. Repeat until no actionable findings remain, with a limit of **three refactoring passes** after the initial analysis. Stop earlier if findings stop improving, a safe change is unclear, or further changes would expand scope. Escalate required scope changes rather than silently making them.

Do not compress formatting, split cohesive declarations arbitrarily, bundle unrelated parameters, introduce speculative abstractions, or change behavior merely to satisfy thresholds. Repeated declarations do not automatically justify a shared abstraction. Do not add suppression/configuration files just to silence warnings. Keep justified exceptions and remaining findings with a short rationale.

## 5. Report

Summarize:

- Supported languages and eligible scope analyzed, including analysis/refactoring passes.
- Actual build/test/analysis commands and observed results, including failures and skipped checks.
- Improvements, remaining actionable findings, justified exceptions, and excluded files with reasons.
- Missing tooling, incomplete measurements, unsupported languages, or other coverage limitations.

Say “no actionable findings in the reviewed scope” only when supported by complete analysis of that scope. Never claim CodeHealth proves correctness, that excluded files were analyzed, or that unavailable checks passed. Follow the calling workflow's readiness rules; do not conceal blockers to declare work complete.

## Adding a language

When the CLI gains support for another language:

1. Verify the actual CLI capabilities and output contract; do not infer them from C# support.
2. Add `references/<language>.md` using the C# profile's section structure. Document file identification, eligible behavior, exclusions, exact CLI language identifier/options, result interpretation (including exit-code limitations), and repository-discovered verification guidance.
3. Add the language and profile link to the table above and explicitly update this skill's frontmatter description so language-based discovery includes it. Update any callers that independently restrict language applicability.
4. Verify the documented invocation and result interpretation against representative files with the updated CLI before claiming analysis support. Keep the shared workflow here rather than copying it into profiles.
