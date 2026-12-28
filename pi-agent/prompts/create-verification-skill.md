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

Read repository instructions, relevant source and documentation, startup configuration and existing tests. Discover how the application is built, run and used, and which tools can verify its real behavior. Trace the full local startup path, including runtime versions, environment configuration, backing services, database initialization and seed data, authentication and any required background processes. Reuse existing test and automation tooling rather than introducing a new stack. Ask only when the target or expected behavior is materially unclear, or when credentials, dependencies or permissions are missing.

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

### Document how to run the project locally

Include a dedicated, ordered local-run guide in `SKILL.md` that a future agent can follow from a fresh checkout through a usable application, not just a test command or a link to another document. Use exact repository-root commands and real configuration names discovered in the repository. Cover each applicable item below, and explicitly mark items that are not required:

1. **Prerequisites and setup:** required runtimes and versions, package managers, local tools, dependency installation commands and any one-time setup. Document commands even when running them requires authorization.
2. **Local configuration:** which example environment files to copy, where configuration belongs, required variables and how to obtain or generate safe local values. Identify secrets that must be supplied by the user without printing or committing them. Do not invent credentials or configuration values.
3. **Database and backing services:** how to start local databases, caches, queues, emulators or containers; the local connection configuration; readiness checks; and the exact migration/schema initialization commands in the correct order. Explain whether seed data is required, how to create it using existing safe scripts or fixtures, what records the verification flow needs and how to confirm they exist. Distinguish a fresh database from an already initialized one; flag destructive or non-idempotent commands and never run them against shared or production resources.
4. **Authentication and authorization:** whether login is required, how to configure local auth or a supported development identity provider, how to provision a local test user and required roles or permissions, and how to sign in for manual and automated verification. Explain any required callbacks, redirects, sessions or tokens without exposing secrets. Use only supported local/test auth flows; do not introduce an authentication bypass. State any external account, credential or permission that blocks local use.
5. **Application startup:** exact commands for every required process, including frontend, backend and workers; their execution order; whether commands run in separate terminals or the background; expected ports and local URLs; and concrete readiness checks. Explain how to reach a usable screen or endpoint, including login and any required initial data, rather than treating a listening port as sufficient.
6. **Shutdown and reset:** how to stop processes and services started for the local run, what state persists, and how to safely reset only isolated local/test data if needed. Keep destructive reset steps optional and clearly labeled.

Keep this guide self-contained for the normal local workflow. Links to repository documentation may provide extra context but must not replace the actual steps. Clearly distinguish steps you executed successfully from repository-documented but unverified steps, and identify missing prerequisites or unsupported local flows instead of guessing. Make the verification command either reuse this documented running environment or start the required components itself, and state which approach it uses.

Provide a simple runnable command that verifies relevant behavior and accepts an explicit output directory for proof. Use the project's available runtime and keep the scripts reusable rather than hard-coding only today's change. Document how future agents can add or adjust checks for new features, bug fixes and refactors without building a general-purpose framework.

## Verify behavior and capture proof

Drive the actual application through its relevant public interfaces and assert expected outcomes, including side effects where applicable. Use real commands, routes and selectors discovered in the repository, not placeholders.

- **Web applications:** use existing browser automation where available. Exercise the user flow, assert the result and capture screenshots of the feature and resulting state, suitable for a PR. A screenshot or successful page load alone is not proof of correct behavior.
- **CLI, API and other applications:** use the appropriate existing tools to assert outputs, exit codes, responses and relevant state changes. Capture useful logs, responses or transcripts instead of forcing screenshots where they add no value.

Save generated proof in a persistent output directory outside disposable runtime state and outside the repository's tracked product files (for example an authorized external evidence directory or the factory's untracked `.factory/` evidence area). Never add, stage or commit generated verification/proof artifacts such as screenshots, logs, recordings or result reports to the repository; the reusable skill and its verification scripts are source files, not generated proof. Include a short result summary identifying what was checked, the source revision and local changes tested, commands used, results and artifact paths. Capture useful failure evidence too. Return nonzero when required checks fail or cannot run; never label skipped or blocked checks as passing.

Keep execution bounded with timeouts. Use isolated local/test resources, track anything the scripts start and clean up only resources owned by that run, including after failure. Preserve evidence after cleanup and do not overwrite previous proof. Never reset shared state, expose secrets, use production resources or introduce paid/external side effects without explicit permission. Do not install dependencies, change product code or upload evidence without authorization.

## Try it and hand it off

Follow the documented local-run guide to bring up the application, including applicable database initialization, seed data and authentication, subject to the authorization and safety constraints above. Confirm the application is usable through its real interface, not merely that its processes started. Run the generated workflow against at least one real relevant behavior, inspect the proof and confirm cleanup leaves the artifacts intact. Check that a safe failed assertion or missing prerequisite produces a nonzero result. Fix problems in the generated scripts and rerun affected checks. If execution is unavailable or unsafe, label the skill as a draft and state exactly what remains unverified; do not invent successful results.

Return the skill path, exact rerun command, prerequisites, actual verification results, proof paths and any limitations. Proof is local by default: future agents can use it in a PR or handoff with the user's authorization. Instruct future agents creating a PR with proof to use the PR tool's `--attach` option to attach inspected, sanitized screenshots or other verification artifacts, verifying the installed command supports that option and confirming the resulting attachments are accessible to reviewers. If `--attach` is unavailable or upload authority is missing, report the attachment blocker rather than inventing support, silently substituting another upload route or adding proof files to the repository. The skill should tell them to run relevant checks on their final changes, inspect the artifacts and report only what was actually verified. It complements existing tests and review rather than replacing them.
