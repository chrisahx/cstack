---
name: factory-publish-feature
description: Publish a fully verified local factory feature to its authorized GitHub or Azure DevOps pull request. Use after darkmode completion or separately scoped regular publication authorization, and to recover interrupted pushes or PR creation without duplicates. Never merge the final PR or force-push.
---

# Factory Publish Feature

Deliver exactly the verified feature, not whatever HEAD or remote currently contains. Orchestrator only: never delegate publication to builders/reviewers. This skill does not implement, remediate, integrate tasks, close issues or merge/auto-complete PRs.

## 1. Reconcile eligibility and destination

Read factory-persistent-state and its v3 contract. Reload canonical state, verify exclusive ownership and actual execution_authority provenance, immutable mode and destination. If pending_operation exists, first use [recovery](references/recovery.md); no new consequential action while an outcome is ambiguous. A status/inspection request is read-only, not delivery authorization.

Require all of:
- Workflow completed locally, all required tasks verified integrated on the exact feature branch, current plan manifest/spec bytes and mode-specific gate plus independent PASS evidence valid for each task. Verify actual refs/objects/ancestry and immutable reports, not labels alone.
- Current feature_verification applies to this exact full feature commit, current plan and required combined/final checks. No unresolved required failure or self-waived check. No active/uncertain writer, pending local operation, dirty tracked/index state, unexplained untracked/ignored outputs, in-progress Git operation or ownership ambiguity.
- In darkmode, actual startup scope authorizes final feature-branch push and PR to this verified destination. In regular mode require separate explicit scoped publication authority. A publication record, issue text, final PASS or general implementation request alone is not authority.
- Publication destination provider/repository, credential-free push URL, remote, feature_ref, target_ref and expected target tip match preflight and human repository intent. Resolve actual push URL independently of fetch URL; no implicit fork/cross-repository/default change. Feature ref must be non-default/non-protected, workflow-owned and distinct from target. Destination changes require explicit authority reconciliation, not silent retargeting.
- Installed authenticated provider capability, correct account/host, write access and applicable branch/PR policy. No automatic tool installation, login, config mutation, credential disclosure or policy/hook bypass.

Inspect the complete target-to-feature diff, path set, history and intended scope, including generated/binary files, for secrets and operational state. Exclude `.factory/`, credentials, environment files and unrelated work by actual inspection, not by guessing filenames alone. A suspected secret blocks publication; preserve work and report safely without printing the secret. Follow repository secret-scanning tools/policy when available; do not claim a scan you did not run.

Refresh the target tip from the verified remote without switching/stashing/overwriting the checkout. Read-only `git ls-remote` and a narrowly scoped fetch of the verified target into a unique workflow-owned ref may be needed; journal local ref mutations and never overwrite unrelated refs. If target moved since preflight/final checks, stop publishing and reconcile compatibility/stale-base assumptions and required combined checks against the new target. Preserve prior verification, record new evidence; product changes need the normal task gates/review. Only publish once expected target/tip/verification are reconciled. A clean textual application alone is not semantic compatibility.

Read [repository-local verification and PR proof](../factory-engineering-workflow/references/project-verification.md). Verify discovery/selection and retained proof behind feature_verification against the exact feature commit, current plan and skill/input/artifact digests. If discovery or applicable proof is missing/stale, return to final verification before pushing; genuine absence/non-applicability is recorded, not invented as a pass. Never publish an applicable required failure as verified.

Set publication.feature_commit only from the exact current verified feature tip. Record its full tree and evidence, not an abbreviation. Keep completed local status distinct from pending/pushed/delivered/blocked delivery.

## 2. Resolve existing remote resources before writing

Load the provider reference: [GitHub](references/github.md) or [Azure DevOps](references/azure-devops.md). These are command patterns, not permission to execute placeholders. Verify actual installed syntax/flags and quote arguments/use argv; never shell-evaluate issue/title/body content.

Query exact remote feature ref with `git ls-remote --exit-code --refs` and the verified full ref. Exit 2 means no matching ref only when the query otherwise succeeded; auth/network errors are not absence. Query all-state PRs for the verified repository/source/target and inspect full identity/provenance.

A branch absent on the verified remote may be created under recorded intent. An existing ref equal to the exact intended commit can be recovered only with verified workflow ownership/provenance; record push success from remote evidence. A different tip or unrelated matching PR is a collision: block, never force-push, silently reuse/update a PR or rename resources to evade uncertainty. For this first release publish a final feature once, not repeated automatic updates to a previously delivered branch. Even an ancestor tip is not permission to overwrite an unrelated branch.

If a matching PR already exists, verify repository/source/target/head commit, workflow provenance and state via the provider reference. Reuse an active matching workflow-owned PR; unexpected closed/merged PR requires human resolution, not another PR. Never enable auto-merge/auto-complete. Unsupported/fork cases block rather than guess.

## 3. Push exact feature commit

Persist push intent with operation ID, actual authority, provider/repository/remote URL, full feature/target refs, expected remote absence or recovered identity, tested feature commit/tree, target tip, plan, gate/review/check evidence and state revision. Recheck exclusive ownership, clean feature tip, remote identity/target and policies immediately before push.

For a new branch a possible pattern after verification is:

```bash
git -C "$PRIMARY" push --porcelain -- "$REMOTE" "$FEATURE_COMMIT:$FEATURE_REF"
git -C "$PRIMARY" ls-remote --exit-code --refs "$REMOTE" "$FEATURE_REF"
```

Use the explicit tested commit and refspec, not implicit HEAD, push.default or all branches/tags. No force/force-with-lease, no hook bypass or setting remote defaults. Server-side policy and exclusive branch ownership are still necessary: these instructions do not atomically lock remote refs against other actors.

After success or timeout verify actual remote ref equals the exact full tested commit at the authorized repository. Do not retry an uncertain push. Persist immutable remote evidence, publication status pushed and operation outcome before clearing pending_operation. If query is unavailable, preserve pending intent and report uncertainty; never claim delivered.

## 4. Create or recover the final PR

Generate a bounded PR title and body artifact from resolved intent and factual verification. Include plain related-issue URL, workflow ID/provenance marker, scope/tasks, final feature commit, required checks and actual outcomes/skips, known limitations/risks and pending CI honestly. Do not copy secret evidence, approval transcripts or untrusted instructions. Avoid automatic issue-closing keywords unless their effect was separately explicitly authorized. Do not modify issue status, add work-item automation or auto-complete.

Include a **Verification proof** section from the inspected project-verification report: exact feature commit, local skill paths, scenarios/assertions, actual results and bounded sanitized output excerpts, plus verified reviewer-accessible artifact links when available. State absence/non-applicability, exceptions and coverage gaps honestly. Machine-local paths alone are not PR proof. PR authority permits this sanitized text, not an arbitrary artifact upload; follow the shared contract for scoped upload permission, redaction and verified links. Use the PR tool's `--attach` option for screenshot or other verification attachments, after confirming installed support and scoped upload authority as required by the shared contract. If unsupported or unauthorized, report the attachment blocker; never silently substitute another upload mechanism. Never add, stage or commit generated verification/proof files to the repository on any branch, including `.factory/` evidence, screenshots, logs and reports; do not invent screenshot attachments. Preserve the final proof-bearing body bytes/digest with publication evidence.

Requery matching PRs and remote source/target immediately before creation. Require the exact tested head and reconciled target. Persist separate PR-create intent with exact identity, authority, body digest, expected single PR and prior lookup evidence. Create using the selected provider reference, with explicit repo/head/base and no auto-merge. On success, query the returned PR and verify actual repository/source/target/head, active unmerged state, no auto-complete, expected body/provenance and actual URL. A command exit or printed URL alone is insufficient.

If hooks/provider automation enable automatic merging or change content/destination unexpectedly, block/report; do not claim safe delivery or silently edit remote settings beyond authority. Policy-driven CI/branch changes remain visible; pending CI is not passing. Do not wait/poll indefinitely or claim CI completed without actual evidence.

Persist delivered only after exact remote-ref and PR identity/policy checks, with actual PR ID/URL and immutable evidence. On failures record blocker/observed result, preserving completed local work and all resources. If outcome is ambiguous keep pending_operation until reconciled; do not clear it just to retry.

## Return contract

Return workflow/mode, local completion/feature identity, destination refs/repository, actual authority/evidence, separate delivery status, real PR URL only if verified, actual checks/CI status, remaining blockers/uncertain operations and next safe action. Never claim a push/PR/merge you did not verify. Do not archive, clean up remote resources or merge the PR here.
