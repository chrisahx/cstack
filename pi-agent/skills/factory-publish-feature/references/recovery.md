# Publication recovery

Use the canonical factory pending_operation and publication records, not a second journal. Read actual request authority, immutable mode, plan/task/check identities, operation preconditions/evidence, local refs/index/worktree, intended provider/repository/remote URL, full feature/target refs, exact tested commit and live/uncertain writers. Do not retry a consequential action while its outcome remains ambiguous. A timeout, authentication failure, missing output or closed Pi session is not proof of failure.

## Reconcile push

Query the verified remote source and target refs read-only using `git ls-remote --exit-code --refs` with exact full refs. Check exit status: missing source with exit 2 after an otherwise valid query is different from access/network failure. Verify actual push destination, not merely fetch URL, and never persist credential-bearing URLs.

| Observation | Action |
| --- | --- |
| Source absent, target unchanged, no active/uncertain operation writer and authoritative query succeeded | Proven noncompletion. Record outcome, then permit a new journaled push only after all publish preconditions and actual authority still hold. |
| Source exactly tested commit, proven workflow ownership, target/check assumptions current | Recover immutable remote evidence, record pushed; do not push again just to regenerate output. |
| Source differs, unexpected target movement, remote/destination changed or branch collision | Preserve state, report blocked and reconcile. No force-push, implicit fast-forward update of unrelated branches, silent rename or stale-check reuse. |
| Query inaccessible/incomplete or operation writer uncertain | Keep pending intent; no second push/PR operation until outcome is known. |

## Reconcile PR creation

Use the provider reference to query **all states** by exact canonical repository, source and target refs. Verify pagination/completeness. Inspect head commit, actual remote source, body/workflow marker, operation evidence, state and absence of auto-merge/auto-complete. A matching title alone is not provenance.

| Observation | Action |
| --- | --- |
| One active workflow-owned PR with exact repository/source/target/head, expected content/provenance, no auto-complete and current verification | Recover its actual ID/URL, record delivered and operation outcome. Do not create another PR. |
| No matching PR after authoritative complete lookup and creation proven not active/uncertain | Record verified noncompletion; recheck source/target/local/check authority, then start a fresh journaled create. An eventually consistent or uncertain lookup is not enough proof: preserve intent and request resolution rather than blindly retrying. |
| Multiple matches, unrelated PR, different head/target/repository, closed/merged PR or changed automation settings | Record collision/blocker and preserve all evidence. No automatic recreation, editing, reopening, completion or retargeting. |
| Provider lookup unavailable/truncated, ambiguous provenance or missing head/policy fields | Keep pending operation; report uncertainty, not absence/delivery. |

If the PR was auto-merged or otherwise changed unexpectedly, report the actual external result and block; never undo remote history or silently claim the required unmerged delivery. If remote CI is pending/failed, say so and follow repository policy without inventing success or unbounded polling.

Recover the exact journaled proof-bearing PR body and retained project-verification report/artifacts. Verify their bytes/digests, tested commit, plan and skill/input identities before reuse. Existing matching PR recovery must also confirm the expected proof section and any published artifact URLs; missing or changed proof blocks delivery rather than silently editing a PR or inventing evidence. Reconcile any uncertain authorized artifact upload before retrying it. Missing/stale local proof returns to final verification; it does not authorize rebuilding, duplicate PRs or remote edits outside scope.

## Checkpoint and resume

Write immutable observed outcome/evidence before atomic canonical-state update. Clear pending intent only when reconciled. Preserve earlier records and actual request provenance; never fabricate human_approval in darkmode. Keep local completed distinct from publication pending/pushed/blocked/delivered. Missing credentials or provider errors do not require rebuilding already completed tasks. Resume delivery only while the exact feature, destination, target assumptions and scoped authority remain valid; changed content needs final re-verification and applicable task gates. Human pause/stop prevents initiating retries.

Report workflow/mode, actual local feature, actual remote source/target, publication result/real PR URL if verified, unresolved operation, blocker and next safe action. Do not delete remote branches, PRs or work items as recovery/cleanup.
