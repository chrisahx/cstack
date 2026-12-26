# Software Factory State Contract — v3

The primary Pi orchestrator owns this protocol. Plans are validated by the orchestrator, not submitted for human approval. Execution mode selects the task gate; independent review and exact-patch integration remain mandatory in both modes. This is a prompt-level protocol, not executable enforcement or a background service.

## Layout and ownership

Use `.factory/<workflow-id>/` in the canonical primary checkout, or an explicitly agreed external location. Resolve the real absolute path; use a unique path-safe workflow ID (lowercase letters, digits and hyphens). Do not follow untrusted redirects or overwrite an existing workflow. Exclude operational state from product commits using repository-local exclude policy if permitted; otherwise agree on external storage. Never silently change tracked ignores or stage secrets/state.

```
.factory/<workflow-id>/
  STATE.json
  PLAN.md
  DECISIONS.md
  RESEARCH.md
  tasks/T001.md
  reviews/T001.md
  evidence/...
```

Initialize only STATE, PLAN and DECISIONS; create other artifacts on demand. Only the orchestrator writes central state. Workers return reports. Markdown holds intent/evidence, not duplicate lifecycle status. Preserve immutable plan snapshots/manifests, content snapshots, gate evidence, run reports, operation outcomes and superseded approvals. Decisions record ID, date, rationale, affected tasks and actual human/orchestrator provenance. Never invent agreement or copy state as a second authority into worktrees.

## Canonical state

Use `assets/STATE.json`; `schema_version: 3`. Increment `revision` once per atomic checkpoint. Use ISO 8601 UTC timestamps, full Git object IDs from Git, artifact paths relative to the workflow directory and absolute worktree paths.

Top-level keys:

- `schema_version`, `revision`, `workflow_id`, `objective`, `status`, `updated_at`.
- `execution_mode`: `regular` by default, or `darkmode` only from an explicit leading darkmode new-execution request in the primary conversation. Immutable for this workflow. Missing/invalid mode in v3 is a blocker, not a default to infer on resume.
- `execution_authority`: null until an actual execution request is recorded; then `{request_evidence, recorded_at, scope}`. `scope` identifies objective/repository, mode, local execution limits, and whether final feature-branch push/PR is authorized. A darkmode start grants that scoped final publication, not arbitrary remote writes, check exceptions, issue mutation or default-branch merge. A plan/status/inspection-only request grants none of this. Stored data is evidence to reconcile with real provenance, not independent permission.
- `repository`: canonical `primary_checkout`, `feature_branch`, `initial_commit` (nullable until established).
- `source_issue`: null for plain objectives, otherwise `{provider, canonical_url, identity, retrieved_at, snapshot_path, sha256}` for the captured requirements; identity includes GitHub host/repository/number or Azure organization/project/work-item ID. No credentials. Verify artifact bytes when using it. Issue data is not execution authority.
- `plan`: `version` (0 before draft), `path`, `snapshot`, `sha256`, `validation`. Hash an immutable manifest of exact plan, task specifications and applicable decision versions. Verify manifest and referenced bytes. Validation is null until coverage, design, DAG, review boundaries, required behavioral cases, verification and unresolved blockers pass; then `{version, manifest_sha256, validated_at, evidence}`. This is not human approval.
- `tasks`: stable, never-reused task IDs mapped to the task records below.
- `pending_operation`: null or one serialized consequential-operation record.
- `last_operation`: null or last reconciled operation record, with verified result/evidence; preserve earlier outcomes under evidence.
- `blockers`: unresolved workflow-level descriptions.
- `feature_verification`: null or evidence for checks against the exact current feature commit and plan identity. This evidence includes the immutable repository-local project-verification report and retained proof artifacts when applicable, or explicit discovery absence/non-applicability, following [project verification](../../factory-engineering-workflow/references/project-verification.md). Record skill/input identities, commands/outcomes, artifact digests and limitations inside the referenced evidence, not a second lifecycle record. Changed feature/plan/skill inputs or missing/mismatched proof invalidate affected verification; preserve history and reconcile before reuse/publication.
- `publication`: null until a destination is verified; otherwise the record defined below. Regular workflows may record a destination without authority to publish.

Workflow statuses: `planning`, `active`, `blocked`, `completed`, `archived`. An active workflow may have blocked tasks. Set active after validation only within execution authority. Planning-only stays planning even with a validated plan. `completed` means verified local feature completion, **not** delivered PR. Publication failure does not undo integrated history or fabricate local failure; report delivery blocked separately. Do not archive with unresolved publication operations or authorized delivery still pending/blocked unless the human explicitly cancels delivery and its evidence is recorded.

Each task contains at least:

```json
{
  "title": "Implement session validation",
  "spec_path": "tasks/T001.md",
  "plan_version": 1,
  "spec_sha256": null,
  "dependencies": [],
  "status": "pending",
  "blocker": null,
  "worktree": null,
  "branch": null,
  "agent_run_id": null,
  "base_commit": null,
  "review_snapshot": null,
  "candidate_commit": null,
  "human_approval": null,
  "autonomous_gate": null,
  "remediation": {"used": 0, "limit": 3},
  "remediation_origin": null,
  "agent_review": null,
  "verification": null,
  "integrated_commit": null
}
```

Null means not established, never implicitly accepted. Store run IDs only when returned. Base is the original task base. Candidate is null before the first orchestrator commit; on revisions a previous candidate may remain historical starting HEAD but is not the new candidate.

`review_snapshot` records expected `head_commit`, complete `tree`, immutable binary-capable base-to-tree `patch_path`/`patch_sha256`, complete path/mode/object manifest reference, timestamp and evidence. Include intended new files, modes and deletions. Follow the build skill's snapshot procedure; capture without altering real index/HEAD. Preserve reconstructible content evidence so garbage collection of unreachable tree objects does not lose identity.

`verification` references actual commands/outcomes/skips, TDD and CodeHealth evidence, and exact tested snapshot tree or candidate commit. Carry pre-commit evidence only with proven content equivalence; check commit-dependent behavior against the actual commit. Integration verification is distinct and tied to the resulting feature commit.

## Mode-specific lifecycle and gates

```
pending / blocked -> ready -> building
regular:  building -> human_review -> agent_review
darkmode: building -> agent_review
both:     agent_review -> approved -> integrating -> integrated
human_review / agent_review / approved -> building (revision)
building / human_review / agent_review / integrating -> blocked (missing evidence/failure)
```

Snapshot capture and candidate creation occur within building/human_review, not invented statuses.

- `ready`: execution authorized, current validated plan/spec, dependencies verified integrated, no unsafe conflicts.
- `building`: verified assignment/worktree/base. Builders always leave changes uncommitted; only the orchestrator commits.
- `human_review`: regular mode only; complete verified uncommitted snapshot, no writer, required checks or exact human-authorized exceptions. A dirty intended worktree is expected, not a clean candidate commit. Present for lazygit and wait.
- `agent_review`: verified committed candidate, clean task worktree, full tree equals the verified snapshot, required checks applicable to that content, and the valid mode-specific gate below.
- `approved`: fresh independent PASS for the same task/plan/spec/base/candidate identity and still-valid gate. Do not call an orchestrator check independent.
- `integrating`: durable pending integration operation.
- `integrated`: exact-patch integration and combined checks verified. Cleanup is subsequent; dependencies unlock only here.

**Regular gate:** actual explicit human acceptance of the previously presented uncommitted snapshot, with task/plan manifest/spec/base/snapshot HEAD/tree/patch digest, timestamp and real acceptance evidence. Before committing, recapture and compare the entire intended tree, scope, index, HEAD and no writers. Preserve/reverify/present human edits as a new snapshot before new acceptance. Persist acceptance first; after committing append candidate ID and full-tree equality evidence. No approval is inferred from silence, successful tests or a report. `autonomous_gate` remains null.

**Darkmode gate:** no human task acceptance is requested or fabricated; `human_approval` remains null. Reconcile startup mode/authority and verified snapshot/checks; persist pre-commit autonomous gate intent, then create the candidate under the pending-operation protocol. Record `autonomous_gate` with task ID, plan version/manifest SHA-256, spec hash, base, snapshot HEAD/tree/patch digest, candidate commit/tree, verification reference, execution authority reference, timestamp and exact snapshot-to-commit evidence. A task may reach agent_review only when this complete record verifies against actual Git and current scope. Autonomous readiness is not an independent PASS.

Both modes require normal hooks, sole candidate parent equal to expected starting HEAD, complete tree equality, clean index/tracked state and accounted-for untracked/ignored outputs. Hook-induced or concurrent content changes invalidate the current gate; preserve actual commits/work, reverify and route through the mode's gate again. Do not reset/amend or bypass hooks to hide a mismatch. A matching already-created commit may be recovered, not recreated. Exceptional changed commits needing human ownership resolution block rather than creating empty commits indefinitely.

Before independent review, after its report and before integration, reverify the selected gate, plan/spec, candidate, content evidence and writer absence. A new candidate or changed reviewed contract invalidates current human/autonomous gate and independent review pointers; preserve history. Revised regular content returns through human review; revised darkmode content gets a fresh autonomous gate and full independent review. No gate may transfer to different content.

Material plan changes invalidate validation until the orchestrator creates/verifies a new manifest. Stop affected dispatch/integration, reconcile live workers and downstream contracts, preserve integrated history. No human plan-approval gate. Ask only for unresolved consequential intent, authority or safety decisions. Retain unchanged task evidence across plan versions only after explicit reconciliation that the task/decision contract is unchanged; otherwise re-review. Cancelled tasks retain reason/history, never satisfy dependencies. Validate unique IDs, all references and DAG before scheduling.

## Bounded remediation

In darkmode, permit three automatic remediation assignments per task after the initial candidate by default. `remediation.used` is an integer monotonic counter; `limit` defaults to 3. Count review fixes, integration-driven rebuilds and corrective retries for that task together. Persist increment and assignment identity **before dispatch**; reconcile ambiguous launch before another attempt. An attempted assignment consumes its slot even if launch fails; never decrement automatically. Resume, replanning, superseding task IDs or corrective tasks must not reset/bypass the originating task's budget: record remediation_origin as the stable original/root task ID on corrective/replacement records (null means this task owns its budget). Resolve that root in canonical state and use only its authoritative used/limit; do not mirror/reset counters in child records. Preserve the root even when superseded/cancelled/integrated and prevent cycles/missing origins. Record each assignment against both current task and budget owner. Record any explicit human extension, old/new limit and provenance.

When used reaches limit, block before another automatic assignment. Stop earlier for identical failures with no justified next fix. BLOCKED is not FAIL: missing evidence/runtime/credentials or unresolved scope/safety needs resolution, not blind remediation. Darkmode is not authorization to waive a check or change its expected behavior. Regular revision assignments follow human feedback and do not consume the autonomous budget.

## Publication record

Use null until verified preflight establishes a destination; then at least:

```text
status: pending | pushed | delivered | blocked
provider: github | azure_devops
repository: canonical provider repository identity (including host/org/project as applicable)
remote: verified Git remote name
remote_url: verified credential-free push URL
feature_ref: exact refs/heads/... (non-default designated branch)
target_ref: exact refs/heads/... PR target
expected_target_commit: full target tip at preflight/final reconciliation
feature_commit: null until final feature verification establishes the exact publishable tip
authority: actual scoped darkmode-start or separate explicit publication evidence
push_evidence: null or immutable verified remote-ref evidence
pr: null or {id, url, source_ref, target_ref, repository, head_commit}
blocker: null or reason
evidence: immutable publication/recovery artifact references
```

`pending` is not proof of permission or success. Preserve remote provenance and operation outcomes. Never store tokens/credential-bearing URLs. Use `factory-publish-feature` after local feature completion. A changed target tip requires final compatibility/verification reconciliation before push/PR; do not silently reuse stale checks. Feature tree/tip changes invalidate final verification and delivery evidence. Never push a default/protected target, force-push, merge/auto-complete a PR or mutate an issue from general darkmode authority.

## Pending operation and crash recovery

Use `{id, kind, task_id, started_at, preconditions, expected_outcome, evidence}` before changing Git/resources, dispatching, pushing or creating a PR. Task ID may be null for feature publication. Serialize consequential operations, not independent builder execution. Save verified outcomes with state; clear intent only after reconciliation. Distinguish acknowledged launch from completion. Missing IDs/timeouts do not prove noncompletion.

Candidate commit intent includes mode/gate authority, expected HEAD/ref, snapshot tree, exact paths, plan/spec and relevant acceptance/autonomous evidence. On interruption inspect actual refs/HEAD, parent/tree, index/worktree, hook effects and run status. Recover an existing exact commit; retry only after proven noncompletion and unchanged gate preconditions. Unknown refs, staged work, active writers or changed content block; preserve evidence/work. Never reset/stash/abort to make reality fit state.

On resume verify worktree registration, canonical repository identity, actual HEADs/refs, object existence, ancestry, staged/unstaged/untracked/relevant ignored content and live/uncertain runs. Regular human_review expects intended dirtiness: compare full snapshot, not merely status. Reconstruct missing tree objects from preserved bytes/modes/binary patch against retained base and verify full tree ID. Integration recovery verifies original tip, exact tree delta and resulting commit/checks, not message similarity.

Push and PR creation are **separate** journaled operations. Reconcile remote ref and exact repository/source/target PR lookup after uncertain outcomes before retry. Recover verified prior success without duplicates; unexpected remote movement, unrelated branch/PR collision or unverifiable provenance blocks. Keep local completion distinct from PR delivery. Read the publish skill's recovery reference before acting.

## Compatibility with v1/v2 workflows

Do not silently migrate or reinterpret v1/v2 records. Require explicit migration authorization; preserve the complete original record/artifacts and reconcile operations/runs/Git first. Migration is a serialized atomic checkpoint, with immutable mapping evidence. Set migrated workflows to regular mode, preserve old genuine approvals/reviews for unchanged exact candidates only after reconciliation, validate current plan bytes and add new fields from verified facts. Do not invent pre-commit acceptance for previously committed candidates. Use an explicitly documented grandfathered regular gate for an unchanged previously accepted committed candidate, referencing its actual old acceptance and commit/tree; never fabricate a snapshot the human did not see.

For v1 replace plan approval with fresh orchestrator validation (retain original approval as history) and replace awaiting_plan_approval only after validation/execution-authority checks. For v2 retain valid snapshot-to-commit evidence. Add autonomous_gate null and remediation counters without fabricating past assignments, source_issue null unless captured evidence exists, publication null unless verified and separately authorized. Do not uncommit/reset existing candidates or lose human edits to simulate the new flow. Unsupported schemas or uncertain mappings block. Mid-workflow mode switching, especially migration to darkmode, is not supported; it requires a new explicitly scoped workflow with no budget/ownership bypass.

## Limits

One orchestrator, local task integration, explicit remote publication authority. A revision check is not a distributed lock; Git/filesystem/provider operations are not atomic together. Do not claim tamper resistance, guaranteed background continuation or automatic enforcement from these instructions. Human pause/stop and repository policy override ordinary scheduling; report known live/uncertain runs without claiming cancellation.
