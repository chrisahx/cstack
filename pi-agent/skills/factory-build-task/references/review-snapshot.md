# Verified snapshot and mode-specific candidate commit

Orchestrator only. Read the factory state contract first. The builder never creates a new candidate commit. In regular mode the human reviews uncommitted changes and the orchestrator commits only after explicit acceptance. In darkmode the orchestrator commits a verified snapshot under startup authority, without fabricating acceptance. Both modes require independent review afterward. These instructions are a protocol, not an unattended script.

## 1. Capture the reviewable content without committing

Verify canonical repository/common Git directory, registered task worktree, branch, expected HEAD, original base ancestry, no in-progress Git operation and no active builder/writer. Inspect staged, unstaged, untracked and relevant ignored files. Identify the exact intended task path set, including human edits explicitly assigned to this task. Unknown/unrelated files are not permission to absorb or discard them: resolve ownership before readiness. Never use blanket `git add -A`, reset, stash or clean.

Build a complete Git tree in a unique temporary **alternate index** outside the worktree using `GIT_INDEX_FILE`. Initialize it from the verified current HEAD with `git read-tree`, add/update/delete only explicitly inspected intended HEAD-relative local-change paths with literal pathspecs, then use `git write-tree`. On revisions, do not try to restage a prior deletion already absent from both HEAD and the working tree; verify that deletion in the original-base-to-tree delta instead. Do not modify the real index or HEAD. Use argv/NUL-safe tooling and literal path handling; paths may contain whitespace, newlines or pathspec metacharacters. A plain `git diff` omits untracked additions and is not sufficient. Compare the real index too: if staged content differs from working files, explain both and resolve which content is intended before presenting the snapshot; do not silently discard staged-only work. Preserve existing staging during capture.

Verify the tree represents all intended changes and no others. Inspect the complete original-base-to-tree delta, not just HEAD-to-working-files (revisions may start at an older accepted candidate). Compare raw NUL-delimited path sets and full tree entries: presence, mode, type and full object ID, including additions, binary files and deletions. Account for tracked modifications outside the intended set; block unexplained content. Unsupported filters, sparse checkout, submodules, symlinks or unusual transitions require a proven safe representation or a blocker, not a text-only approximation.

Persist under a new immutable evidence revision:
- Full base, expected HEAD and tree object IDs; repository, branch and worktree identity; plan/spec identity.
- Complete binary-capable base-to-tree patch with explicit `--binary --full-index --no-renames --no-ext-diff --no-textconv --src-prefix=a/ --dst-prefix=b/` options and its SHA-256.
- NUL-safe complete path/mode/object manifest and sufficient content evidence to reconstruct that exact tree from the retained base if unreachable tree/blob objects are garbage-collected. Verify reconstruction in an alternate index before relying on the artifact. Do not create a commit just to retain a pre-acceptance snapshot.
- Builder report, tested content identity, checks, skips and concerns. Required checks must apply to this exact tree; rerun affected checks after edits.

Recheck HEAD, path set and recaptured tree after capture/checks. Snapshot stability requires no writers, not merely an unchanged HEAD. Leave new task changes uncommitted and preserve the real index. Clean only known temporary alternate-index files you created; keep durable evidence outside the product patch.

## 2. Regular mode: present and wait

Record `review_snapshot` and `verification`; clear current candidate approvals without deleting their history. Transition to `human_review`. Present task objective, absolute worktree path, branch, full base and snapshot HEAD/tree, plan/spec identity, changed files, complete diff artifact, verification and limitations. Suggest `lazygit` in that worktree: staged/unstaged/new files remain in its Files panel. For revisions also provide the full base-to-snapshot diff, since previously accepted commits remain in history.

Stop this task. Neither a ready report, successful tests, a request to inspect, nor silence authorizes a commit. Independent tasks may continue safely.

## 3. Regular mode: accept the exact snapshot

On explicit human acceptance, reload state and verify its actual provenance and the unambiguous previously presented snapshot. Recheck assignment, plan/spec, expected HEAD, no writers and the **complete recaptured tree** against the recorded tree. Check no extra files or changed staged-only content are being absorbed. Do not silently refresh the snapshot when accepting.

If the human edited files, preserve them, reverify and present a new immutable snapshot. Obtain acceptance for that new identity after presentation. No commit yet. A change to plan/spec also needs reconciliation and renewed task acceptance when the reviewed contract changed. Scope/intent ambiguities return to planning; plan validation itself does not need human approval.

If unchanged, persist actual human acceptance bound to task/plan/spec/base/snapshot identities before any commit operation. This acceptance authorizes creating a candidate with exactly that tree, not modifying it.

## 4. Darkmode: verify autonomous readiness

After section 1 capture, verify immutable darkmode execution_mode, actual startup execution_authority, scope, current plan/spec, completed builder/run, full snapshot and applicable required checks. No unresolved writer, ownership issue, pending operation or missing evidence. Do not waive checks from general autonomous authority. Persist review_snapshot and verification plus an immutable pre-commit gate-intent artifact identifying task/plan/spec/base/snapshot and actual execution authority. Keep human_approval null. Do not request human task acceptance, populate human_approval or call this independent approval.

Proceed to section 5 while still building. Changed human-owned or unknown files need ownership resolution, not silent inclusion. Hook-induced/concurrent changes invalidate this readiness: preserve actual work/commits, recapture/reverify and create fresh gate evidence before any independent review. An unresolved non-idempotent hook or existing changed commit requiring ownership resolution blocks rather than loops or resets history. Remediation assignments share the durable three-assignment budget; snapshot/commit capture is not permission to bypass it.

## 5. Create and verify the candidate (orchestrator, both modes)

For this section, "accepted tree/paths" means the genuinely accepted regular snapshot or the verified darkmode snapshot; it never implies human acceptance in darkmode. Verify the selected gate's actual authority again immediately before staging.

Checkpoint candidate-commit intent using `pending_operation`: mode and actual authority, expected task HEAD/ref, accepted tree and path set, regular acceptance reference or darkmode gate-intent reference, and expected result. Require exclusive task-worktree access. Stage only explicitly accepted paths with literal/NUL-safe handling. Verify the **entire** real index tree equals the accepted snapshot tree, with no unintended staged files; inspect the full staged diff. Verify working files still match. If the index or files cannot be reconciled without overwriting unknown work, stop.

Commit locally using normal repository hooks/conventions. Never bypass hooks or amend/reset previously reviewed history. Verify success, assigned branch/ref/HEAD, sole parent equal to expected starting HEAD, complete committed tree exactly equal to the accepted tree, full base-to-candidate delta, clean tracked/index state and accounted-for untracked/ignored outputs. Pre-commit check evidence carries forward only with proven content equivalence; run any checks dependent on committed metadata against this exact commit. No source changes during finalization.

If hooks or concurrent activity change content, preserve the actual result and evidence, invalidate current human/autonomous gate and review pointers and return changed content through verification and the selected mode-specific gate. Regular mode requires renewed human review; darkmode requires fresh autonomous readiness, not fabricated acceptance. Do not claim acceptance merely because a commit succeeded. If a changed commit already exists, preserve it and present a fresh complete snapshot; any further task edits remain uncommitted until the selected gate is satisfied. Do not automatically rewrite it to hide the failure.

Persist the full candidate_commit and snapshot-to-commit tree-equality/verification mapping. In regular mode append it to actual human acceptance, keep autonomous_gate null and transition human_review -> agent_review. In darkmode record a complete autonomous_gate under the factory contract, keep human_approval null and transition building -> agent_review. Delegate fresh independent review through factory-adversarial-review; readiness is not a PASS. Regular mode needs no second approval solely for committing byte/mode-identical content.

## 6. Recover interruption

Keep pending selected-gate/commit intent durable until its outcome is verified. Recovery must verify regular actual acceptance or darkmode authority and gate intent, never invent either. Inspect actual HEAD/ref, sole parent, committed tree, index/worktree and hook evidence before retrying. An already-created exact commit is recovered, not recreated. If noncompletion is proven, recheck the still-current mode-specific verified snapshot and gate before retrying. Changed content, ambiguous commit outcome, unknown staged work or a live writer blocks further consequential actions. Preserve every snapshot, acceptance and commit; never infer approval from a state label.
