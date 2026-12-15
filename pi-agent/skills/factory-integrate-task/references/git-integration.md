# Git Integration Checks — v0.1

Read when preparing or verifying a task integration. These are command examples, not an unattended script. Resolve and quote real paths and full Git IDs; never execute placeholder text or interpolate untrusted strings into shell commands. Check exit status for every command. Use Git tooling available in the actual harness. The orchestrator must be the exclusive writer to the feature checkout; Git and a state file alone do not provide a factory-wide lock.

## Identity and preflight

Resolve PRIMARY, TASK, BASE, CANDIDATE, FEATURE_REF (full `refs/heads/...`), TIP, SCRATCH and EVIDENCE from the reconciled workflow. Keep evidence outside the product patch; use an absolute verified evidence path. Verify the primary and task worktrees refer to the same canonical Git common directory (resolve relative results to absolute paths). Inspect:

```bash
git -C "$PRIMARY" worktree list --porcelain
git -C "$PRIMARY" symbolic-ref HEAD
git -C "$PRIMARY" rev-parse --verify "$FEATURE_REF"
git -C "$PRIMARY" rev-parse HEAD
git -C "$PRIMARY" status --porcelain=v1 --untracked-files=all
git -C "$TASK" symbolic-ref HEAD
git -C "$TASK" rev-parse HEAD
git -C "$TASK" status --porcelain=v1 --untracked-files=all
git -C "$PRIMARY" cat-file -t "$BASE"
git -C "$PRIMARY" cat-file -t "$CANDIDATE"
git -C "$PRIMARY" merge-base --is-ancestor "$BASE" "$CANDIDATE"
git -C "$PRIMARY" merge-base --is-ancestor "$BASE" "$TIP"
git -C "$PRIMARY" log --oneline "$BASE..$CANDIDATE"
```

Require commit objects, matching refs, no unexpected histories/merges, and actual integrated dependency commits as ancestors of TIP. Inspect per-worktree Git state for merge, rebase, cherry-pick, revert, bisect or sequencer activity; use `git rev-parse --git-path` to locate relevant files in the proper checkout. Check full status output as well as porcelain. Check submodules where present. Never stash, switch, abort or reset unrelated work. If the target is the default branch or protection is uncertain, stop. A clean porcelain result does not establish exclusive ownership or absence of ignored files.

## Exact patch identity (conservative v0.1)

Obtain the changed path set using raw NUL-delimited output (no rename detection), and compare tree entries using a NUL-aware parser; do not split on spaces or newlines. Git paths can contain tabs, whitespace and unusual bytes. Use literal pathspecs when querying individual paths, or parse full tree listings. Treat missing entries as absent. Check all affected parent paths for file/directory or other type collisions. Rename changes appear as deletion and addition. Compare mode, type and full object ID, including deletion and addition. Do not infer identity from text-only diff, `patch-id`, commit message or statistics.

```bash
git -C "$PRIMARY" diff --no-renames --name-only -z "$BASE" "$CANDIDATE" --
git -C "$PRIMARY" ls-tree -r -z --full-tree "$BASE"
git -C "$PRIMARY" ls-tree -r -z --full-tree "$CANDIDATE"
git -C "$PRIMARY" ls-tree -r -z --full-tree "$TIP"
```

Require the base and TIP entries for all changed paths to be identical. If a task touches a path already changed by another integrated task, stop even if Git could merge it. This conservative rule deliberately trades throughput for a simpler proof. It can be relaxed only by a separately designed and verified policy. Also assess semantic conflicts in unchanged paths, interfaces, migrations, configuration and external resources. Replanning or rebuilding is required when the approved assumptions no longer hold.

For v0.1 block changes involving submodule gitlinks, symlinks, unusual file/directory transitions, sparse checkout or custom filters when their effects cannot be proven safely. Ordinary binary and executable-bit changes can be represented by the diff below; verify them by tree identity too. If the reviewer did not receive sufficient evidence for such content, return to review.

Export the binary-capable patch with explicit diff options (no external diff/text conversion, no rename detection, full IDs and fixed prefixes); record its SHA-256. The review may have used a different textual rendering: verify the approved commit identities and complete tree delta, not just a rendering hash. If a recorded diff artifact is required for approval, verify that artifact's own recorded digest as well.

```bash
git -C "$PRIMARY" diff --binary --full-index --no-renames --no-ext-diff --no-textconv --src-prefix=a/ --dst-prefix=b/ "$BASE" "$CANDIDATE" -- > "$EVIDENCE/reviewed.patch"
```

Use a new immutable evidence location; do not overwrite existing artifacts. Check the command succeeded and the patch is nonempty.

## Prepare a detached scratch commit

After persisting intent and checking the unique scratch path is authorized and absent, create a detached worktree at TIP, then verify registration, HEAD, cleanliness and common Git directory before recording creation outcome.

```bash
git -C "$PRIMARY" worktree add --detach "$SCRATCH" "$TIP"
git -C "$SCRATCH" apply --check --index "$EVIDENCE/reviewed.patch"
git -C "$SCRATCH" apply --index "$EVIDENCE/reviewed.patch"
git -C "$SCRATCH" diff --cached --check
git -C "$SCRATCH" diff --cached --name-status --no-renames
```

The apply steps belong to the pending integration operation, not the creation operation. Never use `--3way`, `--reject`, whitespace fixing, forced checkout or automatic conflict edits. If whitespace checks report existing approved whitespace issues, follow repository policy; any source change requires a new candidate. Verify no unstaged changes or unexpected files. Obtain the staged tree with `git write-tree` and compare against TIP and CANDIDATE: the changed path set must exactly equal the reviewed set; every resulting touched entry must equal CANDIDATE; all other entries must equal TIP. This also handles deletions. If a path conflict or unsupported tree entry prevents proof, stop.

Commit using normal repository hooks and conventions. Use an explicit message (as an argument or file, not shell evaluation) identifying the task and candidate provenance where permitted. Do not use `git add -A`. After commit verify its sole parent is TIP and its tree equals the verified staged tree; repeat exact path and entry checks against the committed tree. Record the full integration commit and tree IDs durably before any branch advancement. Keep scratch worktree until outcome is reconciled. Run required checks against this exact commit; verify clean tracked state and account for untracked/ignored outputs afterward.

## Advance the recorded feature branch

Recheck all gates, target TIP and clean primary checkout, and ensure the integration commit is a direct child of TIP. Require exclusive target access. Then use a fast-forward-only merge to the verified commit. Never use a merge strategy that creates a different tree or a force update.

```bash
git -C "$PRIMARY" merge --ff-only "$INTEGRATION_COMMIT"
git -C "$PRIMARY" symbolic-ref HEAD
git -C "$PRIMARY" rev-parse HEAD
git -C "$PRIMARY" rev-parse --verify "$FEATURE_REF"
git -C "$PRIMARY" status --porcelain=v1 --untracked-files=all
```

Require the exact integration commit and tree at the recorded feature ref and primary HEAD. Run required primary-checkout checks if the plan or environment demands them. A failure or unexpected ref movement after this operation is a recovery issue; preserve the observed result and stop, without resetting or repeating the merge. Save integration evidence against the exact commit. Do not push or merge to the default branch.
