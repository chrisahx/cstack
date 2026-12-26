---
description: Create a reusable project verification skill with runnable checks and proof of work
argument-hint: "[app or feature focus]"
---

# Create a project verification skill

<verification-request>
$ARGUMENTS
</verification-request>

Read and understand the current repository, then create or update a skill that future agents can use to verify features, fixes and refactors and show the user proof that their changes work. Build the skill and working scripts, not another generator prompt or a testing checklist. Use the request above as the focus; otherwise target the repository's primary application.

## Understand the project

Read repository instructions, relevant source and documentation, startup configuration and existing tests. Discover how the application is built, run and used, and which tools can verify its real behavior. Reuse existing test and automation tooling rather than introducing a new stack. Ask only when the target or expected behavior is materially unclear, or when credentials, dependencies or permissions are missing.

## Build the skill

Target the agent running this prompt, not a fixed set of agents. Resolve the repository root and use that agent's project-local skill location and conventions:

- Pi, OpenCode or Codex: `<repository-root>/.agents/skills/verify-<app>/`.
- Claude Code: `<repository-root>/.claude/skills/verify-<app>/`.
- Another agent: establish its supported project-local skill location first.

Do not write to a user-global directory or a nested working directory by mistake. Extend an existing relevant verification skill instead of duplicating it, preserving existing local work.

Keep the package small:

```text
verify-<app>/
  SKILL.md
  scripts/       # reusable verification scripts belonging to this skill
```

Put newly generated helpers inside the skill's own `scripts/` folder, not `/scripts` or a repository-root scripts folder. They may invoke existing repository tests or automation scripts in place. Add supporting files only when needed; do not create a feature map, per-feature documentation or a coverage catalog.

In `SKILL.md`, explain when to use the skill, prerequisites, exact commands from the repository root, how to select or adapt checks for a change, where proof is saved and how to clean up. Follow the active agent's skill format, with a matching `name` and concise `description` in YAML frontmatter.

Provide a simple runnable command that verifies relevant behavior and accepts an explicit output directory for proof. Use the project's available runtime and keep the scripts reusable rather than hard-coding only today's change. Document how future agents can add or adjust checks for new features, bug fixes and refactors without building a general-purpose framework.

## Verify behavior and capture proof

Drive the actual application through its relevant public interfaces and assert expected outcomes, including side effects where applicable. Use real commands, routes and selectors discovered in the repository, not placeholders.

- **Web applications:** use existing browser automation where available. Exercise the user flow, assert the result and capture screenshots of the feature and resulting state, suitable for a PR. A screenshot or successful page load alone is not proof of correct behavior.
- **CLI, API and other applications:** use the appropriate existing tools to assert outputs, exit codes, responses and relevant state changes. Capture useful logs, responses or transcripts instead of forcing screenshots where they add no value.

Save proof in a persistent output directory outside disposable runtime state. Include a short result summary identifying what was checked, the source revision and local changes tested, commands used, results and artifact paths. Capture useful failure evidence too. Return nonzero when required checks fail or cannot run; never label skipped or blocked checks as passing.

Keep execution bounded with timeouts. Use isolated local/test resources, track anything the scripts start and clean up only resources owned by that run, including after failure. Preserve evidence after cleanup and do not overwrite previous proof. Never reset shared state, expose secrets, use production resources or introduce paid/external side effects without explicit permission. Do not install dependencies, change product code or upload evidence without authorization.

## Try it and hand it off

Run the generated workflow against at least one real relevant behavior, inspect the proof and confirm cleanup leaves the artifacts intact. Check that a safe failed assertion or missing prerequisite produces a nonzero result. Fix problems in the generated scripts and rerun affected checks. If execution is unavailable or unsafe, label the skill as a draft and state exactly what remains unverified; do not invent successful results.

Return the skill path, exact rerun command, prerequisites, actual verification results, proof paths and any limitations. Proof is local by default: future agents can use it in a PR or handoff with the user's authorization. The skill should tell them to run relevant checks on their final changes, inspect the artifacts and report only what was actually verified. It complements existing tests and review rather than replacing them.
