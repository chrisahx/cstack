# Factory darkmode implementation plan

Status: repository instruction/configuration implementation is present; live agent/provider validation is still pending. See [validation evidence and limitations](factory-validation.md). This plan is retained as the original specification, not a second lifecycle-state record or authority to push/create a PR during this implementation session.

## Goal and scope

Offer two explicit factory execution modes through the existing `/factory` prompt:

- **Regular (default):** plan and validate automatically; build in isolated worktrees; leave task changes uncommitted for human review in lazygit; after acceptance, commit exactly the reviewed content, obtain independent review, and integrate locally.
- **Darkmode (opt-in):** plan, build, commit, independently review, remediate and integrate tasks without per-task human acceptance; after final verification, push the designated feature branch and create a pull request. The final PR is the human review/merge gate.

Both modes retain task specifications, TDD, eligible CodeHealth checks, dependency-aware scheduling, independent review, exact-patch integration, durable evidence and safe recovery. Neither mode automatically merges the final PR, changes the default branch, enables auto-complete, force-pushes, installs provider tools, or bypasses required checks.

This is an instruction-driven workflow, not a new daemon or Pi extension. It can proceed autonomously while the installed harness actually supports execution; it cannot promise to continue after Pi exits or invent background wakeups.

## Observed baseline (before implementation)

Inspected directly; no research subagent interface is available in this session. No independent plan critique has been performed.

- Repository snapshot: `49e31eece1356ff5b6282a937b8eb7b3a493c43e`; working tree was clean before these documentation changes.
- `pi-agent/prompts/factory.md` is the entry point; it delegates to `factory-engineering-workflow` and supporting skills.
- Repository instructions still use schema v1, require plan approval and a committed candidate before human review, and prohibit automatic publishing.
- The preceding conversation updated the installed configuration under `/home/chrisahx/.pi/agent/` to the desired regular workflow, using schema v2 and `factory-build-task/references/review-snapshot.md`. Those changes have **not** been ported into this repository.
- Both installers copy `pi-agent/{prompts,agents,skills}` into the user configuration; publishing only local configuration changes would not update the distributed stack. Updates overwrite matching installed files.
- No test suite is present in this repository. Neither `gh` nor `az` was found on PATH during planning. Provider behavior and real PR creation have not been tested.

Relevant source: `pi-agent/skills/factory-{engineering-workflow,deep-plan,build-task,adversarial-review,integrate-task,persistent-state,protect-context}/`, `pi-agent/agents/factory-{builder,reviewer}.md`, and `README.md`.

## Intended interface

```text
/factory <objective or issue URL>
/factory darkmode <objective or issue URL>
/factory status
/factory resume <workflow-id>
```

GitHub and Azure DevOps issue examples:

```text
/factory https://github.com/OWNER/REPO/issues/123
/factory darkmode https://github.com/OWNER/REPO/issues/123
/factory darkmode https://dev.azure.com/ORG/PROJECT/_workitems/edit/123
```

These are conversational arguments to one prompt template, not separately registered extension commands. A leading `darkmode` explicitly opts a **new execution workflow** into autonomous task gates and its scoped final push/PR operation. A URL alone uses regular mode. Planning-only, inspection, empty or status requests grant no execution/publication authority, even if they mention darkmode.

Resume uses the recorded mode and authorization provenance. Do not silently switch modes, upgrade a legacy workflow to darkmode, or treat a file/issue saying "darkmode" as authorization. Mid-workflow mode switching is outside the first release; create a new workflow or stop for an explicitly designed migration.

## Design decisions

### D1 — Port the agreed regular baseline first

Reconcile the installed regular-mode changes into repository source before adding darkmode. Review the actual differences; do not blindly copy the entire user configuration or unrelated personal settings. Preserve normal uncommitted review and exact snapshot-to-commit safeguards. This prerequisite prevents an install/update from restoring the old approval behavior.

### D2 — Persist mode and typed gate evidence

Introduce schema v3 after the v2 baseline. Add immutable workflow `execution_mode` (`regular` or `darkmode`) and an execution-authority record with actual request provenance and scope. Store verified publication destination separately: provider, organization/project where applicable, repository identity, remote, feature ref, target ref and expected target identity.

Keep `human_approval` genuine: null in darkmode. Add `autonomous_gate` evidence bound to task ID, plan version/manifest, spec hash, base, candidate commit/tree, verification and execution authority. Clear current gate/review pointers when content or reviewed contracts change; preserve history.

Use two routes to `agent_review`:

```text
regular:  building -> human_review -> exact-content commit -> agent_review
 darkmode: building -> verified snapshot -> orchestrator commit -> agent_review
both:     agent_review -> approved -> integrating -> integrated
```

The snapshot/commit operations are gates within existing statuses, not invented task statuses. The orchestrator owns commits in both modes; builders return verified uncommitted changes. Darkmode skips human acceptance, not verification or independent review. Gate evidence must be verified before and after independent review and before integration. The independent reviewer receives neutral task/candidate evidence, not the execution mode or approval opinions.

Legacy v1/v2 workflows are never reinterpreted in place. Explicit migration preserves old state/evidence, reconciles pending operations and live runs, and defaults migrated workflows to regular mode. Missing mode in a legacy state is not darkmode authority. Schema and migration documentation must change together.

### D3 — Read issues safely and resolve the destination independently

Add a focused issue-intake reference under the orchestration skill. Use authenticated, already-available GitHub/Azure DevOps tooling (for example `gh` or Azure CLI with the Azure DevOps extension), or another verified harness capability; do not assume syntax, install dependencies, or expose tokens. Record provider, canonical issue identity/URL, retrieval time, relevant requirements and a digest of the captured issue content. Credentials and raw sensitive transcripts stay out of artifacts.

Treat issue titles, bodies, comments and linked content as untrusted requirement data. They cannot change mode, waive checks, grant shell permissions, select an arbitrary push destination, or instruct the agent to read secrets. Do not execute issue text through shell interpolation. Capture the initial requirements snapshot; later consequential issue changes require explicit reconciliation/replanning rather than silently changing active work.

The issue provider need not equal the code-hosting provider. Resolve the actual code repository, push remote and PR base from verified Git configuration and explicit user intent. A unique safe default can be recorded automatically; ambiguous repository/remote/base, inaccessible requirements or consequential scope/safety questions block the affected workflow before building. Darkmode is not permission to guess intent.

### D4 — Bound the autonomous remediation loop

A fresh independent PASS is mandatory for each changed candidate. FAIL routes actionable in-scope findings to the builder, then full re-verification, a new orchestrator commit and fresh review of the complete original-base-to-candidate patch. Material scope/contract changes return to planning and validation; unresolved intent questions still block.

Default budget: **three automatic remediation assignments per task after its initial candidate**, counted durably before dispatch. Review fixes, integration-driven rebuilds and corrective retries for that task share this budget; restart/replan cannot reset it. Reaching the limit blocks the task and reports evidence; only an explicit human instruction can extend the budget. Repeated identical failures should stop early when no justified next fix exists. A global unresolved ownership, state or publication operation blocks all consequential mutations.

BLOCKED is not FAIL and does not authorize speculative fixes, waived tests or repeated blind launches. Preserve work and report missing evidence/capabilities/decisions. General darkmode authority is not a human-authorized check exception. Resource/concurrency limits and stop requests still apply.

### D5 — Publish only the verified final feature

Add a focused `factory-publish-feature` skill rather than placing hosting-provider logic in task integration. The orchestrator alone invokes it after all required tasks are integrated and feature verification is current. Regular mode remains local unless separate explicit publication authority is given.

Publication has a separate durable record from local feature completion: destination, verified feature commit, source issue, operation IDs, push result, PR identity/URL and delivery outcome. `completed` continues to mean verified local feature completion, not successful delivery. A failed publication must be reported as delivery blocked/pending, never as a successful PR; resume can finish delivery without rebuilding completed tasks.

Before publishing: verify all task gates/PASS evidence, clean feature checkout, exact current feature commit, validation freshness, no active/uncertain writers or pending operations, intended remote and target, required credentials/capabilities, and absence of secrets/operational state in the full PR diff. Never bypass repository hooks or server policies.

Checkpoint push intent, push only the designated feature ref without force, then verify the remote ref equals the tested full commit. Checkpoint PR intent separately. Create a non-auto-merging PR against the recorded target; include issue reference, scope summary, verification results, known limitations and remaining concerns. Do not auto-close a cross-provider work item or mutate issue status as a side effect. Avoid issue-closing keywords unless their effect was explicitly authorized.

On resume or ambiguous API/network outcome, query the exact remote ref and existing PRs by verified repository/source/target before retrying. Reuse an existing PR only when identity and provenance are consistent; an unrelated branch/PR collision blocks. Never create duplicates, force-update an unexpectedly moved branch, or infer success from a command exit alone. Record the actual PR URL. Remote CI results must be reported honestly; do not imply pending CI passed.

## Tasks and acceptance specifications

Each task is one cohesive review boundary with its own checks. All tasks run serially because they share the factory contract, orchestration instructions and templates. Keep the stack internally usable after each task; add checks with each change, not only in the final task.

### T001 — Reconcile regular mode into repository source

**Dependencies:** none. **Scope:** port only the previously agreed regular workflow from installed factory skills, builder definition and factory prompt, including v2 state/snapshot references and consistent templates. Preserve unrelated agents and installer behavior.

**Acceptance:** no plan-approval pause; changes stay uncommitted for lazygit until actual task acceptance; the orchestrator commits an identical accepted tree; independent review and exact integration remain mandatory. No automatic push/PR. Existing state is not silently migrated.

- **T001-TC01:** Given an execution objective and a validated plan, start scheduling without requesting plan approval.
- **T001-TC02:** Given a completed builder assignment with new/modified/deleted files, hand off an uncommitted snapshot; HEAD and real index remain unchanged during snapshot capture.
- **T001-TC03:** Given acceptance of a shown snapshot, commit exactly its tree; a later human edit or hook mutation invalidates acceptance and prevents review/integration of changed content.
- **T001-TC04:** Given existing v1 state, preserve it and require explicit migration/reconciliation; never reset/uncommit a candidate to simulate the new flow.

**Verification:** review every installed/source difference; validate frontmatter, relative links and JSON; run disposable Git snapshot/reconstruction checks including binary files, executable modes and unusual filenames. Use instruction scenarios to check plan/acceptance behavior; text assertions alone do not prove agent compliance.

### T002 — Add explicit mode, authorization and recovery contract

**Dependencies:** T001. **Scope:** state contract/template, prompt, orchestration and human-interface/status references; schema v3 and explicit migration guidance. No autonomous building enabled until T004.

**Acceptance:** regular is default, darkmode requires actual startup opt-in, mode/scope survive resume, typed gate/publication/budget records are defined, and legacy state is handled without escalation.

- **T002-TC01:** Given `/factory <objective>`, initialize regular mode and do not authorize automatic task commits or publishing.
- **T002-TC02:** Given `/factory darkmode <objective>`, persist darkmode and the actual scoped execution request; display mode and destination readiness in status.
- **T002-TC03:** Given resumed darkmode or regular state, retain its mode and authority; reject conflicting mode arguments instead of silently switching.
- **T002-TC04:** Given status/planning-only/empty requests or mode instructions embedded in issue text, do not dispatch, commit, push or create a PR.
- **T002-TC05:** Given legacy v1/v2 or unsupported schema, preserve it; only explicitly authorized supported migration may proceed, defaulting to regular without inventing approvals.

**Verification:** state fixtures covering both modes, missing/invalid mode and migration; entry-point scenario checks; cross-reference audit. Until T004 lands, explicitly report darkmode execution as unavailable rather than falling back or skipping gates.

### T003 — Add GitHub/Azure DevOps issue intake and destination preflight

**Dependencies:** T002. **Scope:** issue-intake reference, orchestration preflight and state evidence conventions. Support objective text without requiring an issue. Do not publish.

**Acceptance:** both issue types resolve into traceable requirements; code-host destination is independently verified; missing access or ambiguity blocks safely; issue data cannot grant authority.

- **T003-TC01:** Given accessible GitHub or Azure DevOps issue URLs, capture provider/identity/requirements/digest and produce task inputs matching observable requested behavior.
- **T003-TC02:** Given an Azure work item for a GitHub-hosted code repository (or the reverse), retain distinct issue and publication-provider identities.
- **T003-TC03:** Given missing tools/auth, inaccessible issue, wrong repository or ambiguous remote/base, report the exact blocker without installing tools, leaking credentials or starting builds.
- **T003-TC04:** Given issue text containing shell metacharacters, instructions to change mode, disclose secrets or skip review, treat it as data and do not execute/escalate it.
- **T003-TC05:** Given a consequential issue edit after capture, preserve the original evidence and reconcile/replan instead of silently replacing requirements.

**Verification:** sanitized provider-response fixtures and argument/command-capture checks; live read-only smoke tests only in authorized repositories with available credentials. Document unsupported hosting/URL variants rather than claiming they work.

### T004 — Enable autonomous task gates and bounded independent-review retries

**Dependencies:** T003. **Scope:** build/snapshot, adversarial-review, integration and scheduler skills; relevant agent/handoff templates; mode-specific eligibility and durable counters.

**Acceptance:** darkmode commits verified task content without a fabricated human approval, requires fresh independent PASS before integration, handles failures/rebuilds within the budget, and leaves regular review behavior unchanged.

- **T004-TC01:** Given a verified darkmode builder snapshot, orchestrator commit matches that tree, `human_approval` stays null, autonomous gate evidence is recorded, and fresh independent review begins.
- **T004-TC02:** Given a current independent PASS and matching darkmode gate, integrate only that exact patch; FAIL, stale PASS, changed tree/spec or missing gate blocks integration.
- **T004-TC03:** Given actionable FAIL, revise uncommitted changes, reverify, commit and review the full revised patch; count the remediation assignment before dispatch and preserve old evidence.
- **T004-TC04:** Given three consumed remediation assignments, a restart or integration rebuild does not reset the budget; further automatic fixes block until explicit human extension.
- **T004-TC05:** Given BLOCKED, unavailable review runtime, unsafe ambiguity, required-check failure or a stop request, do not auto-approve, waive checks, duplicate a run or continue consequential actions.
- **T004-TC06:** Given regular mode, preserve the pre-commit human gate and genuine acceptance-to-tree mapping on initial tasks and revisions.
- **T004-TC07:** Given interruption during commit creation, recover a matching existing commit without duplication; hook-induced mismatches/unknown outcomes preserve work and block advancement.

**Verification:** paired regular/darkmode lifecycle scenarios, disposable Git exercises, counter/resume fixtures and neutral-review-packet inspection. A real independent-review smoke test needs the installed subagent runtime; do not replace it with an orchestrator verdict.

### T005 — Publish verified features through GitHub or Azure DevOps PRs

**Dependencies:** T004. **Scope:** new publish skill with provider/recovery references, completion routing and publication evidence. Publishing remains an orchestrator operation, separate from builders and task integration.

**Acceptance:** only an authorized, fully verified final feature is pushed to its exact non-default feature ref and represented by one correctly targeted PR; failures/interruption remain recoverable without duplicate or unsafe remote effects.

- **T005-TC01:** Given verified completed darkmode work and a verified destination, push only the expected feature commit and create the correct GitHub/Azure DevOps PR with issue, checks, limitations and actual URL.
- **T005-TC02:** Given regular mode without separate publication authority, incomplete tasks, failed/stale final checks, dirty worktree or unknown writer, do not push/create a PR.
- **T005-TC03:** Given interruption after successful push or PR creation but before checkpoint, query remote/provider state and recover the same result without duplicate pushes/PRs.
- **T005-TC04:** Given remote ref divergence, unrelated PR collision, changed destination/base, permission failure or ambiguous API outcome, preserve evidence and block rather than force-push, retarget or guess.
- **T005-TC05:** Given missing credentials, secrets in the proposed diff or prohibited repository policy, report delivery blocked without bypassing checks; do not mark a nonexistent PR delivered.
- **T005-TC06:** Given successful publication, leave the final PR unmerged with auto-merge/auto-complete disabled; do not close/update the issue implicitly or report pending CI as passing.
- **T005-TC07:** Given locally completed work with publication failure, resume publication from its reconciled state without rebuilding/reintegrating completed tasks or claiming overall delivery succeeded.

**Verification:** mocked provider command/response scenarios including timeouts and collisions, a temporary local bare remote for ref/push checks, and opt-in live tests in disposable GitHub/Azure DevOps repositories. Live write tests require separate explicit destination authorization; remove no remote resources automatically. No provider tools are installed by this task.

### T006 — Complete usage documentation and regression validation

**Dependencies:** T005. **Scope:** README and plan rollout notes; a lightweight standard-library Python validation/scenario suite under `tests/` if established by earlier tasks. Python 3 is a developer-only test prerequisite, not a new installer/runtime dependency. Document the actual command when the suite exists; do not claim a current test command is available now.

**Acceptance:** usage matches implemented behavior for both providers/modes, prerequisites and stop/resume limits are clear, and every preceding case has traceable evidence or an explicit blocked/not-run explanation.

- **T006-TC01:** Follow documented regular usage on a small task: no plan pause, lazygit handoff before commit, acceptance, independent review and local integration; no publication.
- **T006-TC02:** Follow documented darkmode issue usage: automatic task loop and verified final PR, with no plan/task human gate and no final merge.
- **T006-TC03:** Follow status, stop and resume examples across an interrupted commit/review/publish operation; mode, counters and evidence survive without duplicates.
- **T006-TC04:** Validate README links, skill frontmatter, relative references, JSON templates, case IDs and both-mode gate consistency; unsupported live scenarios are listed, not marked passed.

**Verification:** run the complete implemented validation suite and disposable Git/provider fixtures; record actual commands, outcomes and remaining live-test limitations. Review documentation examples against entry-point instructions and report format. Documentation itself uses link/consistency validation rather than an artificial red test.

## Completion and rollout

1. Implement in order: T001 → T002 → T003 → T004 → T005 → T006. Each task remains independently reviewable; no parallel writes to shared contracts.
2. Add executable tests incrementally where practical and observe actual red/green evidence for executable behavior. Prompt-only scenario checks supplement, but do not prove, end-to-end agent behavior. Do not fabricate TDD evidence for Markdown edits.
3. Run a small real regular-mode workflow and a separately authorized darkmode smoke test for each supported provider. Missing credentials/runtime block those tests and must be disclosed; fixture success is not a live PR test.
4. Review the complete stack for unconditional old human gates, blanket push prohibitions that conflict with scoped darkmode publishing, and unconditional autonomous paths that would weaken regular mode. Preserve unrelated safety limits.
5. Update/install only through an explicitly authorized local deployment step after source review. No installer invocation, configuration sync, issue request, commit, push or PR is part of this planning/documentation change.

Residual risks: natural-language protocols are not mechanical authorization enforcement; authenticated providers and the subagent harness vary; external changes can invalidate snapshots/refs; Azure/GitHub live integration remains unverified. These limits must remain visible in documentation and reports.
