# Evidence and identity checks (orchestrator only)

These are inspection patterns, not a script or authorization to mutate Git. Adapt to the real repository and paths. Use the `factory-persistent-state` contract for resource operations and approval provenance. Never pass shell access to `factory-reviewer` merely to make evidence gathering convenient.

## Before dispatch and after report

Verify canonical primary checkout and registered task worktree, repository identity (including the resolved common Git directory), task branch, expected base/candidate IDs, candidate object existence, base ancestry, exact HEAD and worktree cleanliness. Verify the actual selected gate: regular human acceptance or darkmode autonomous_gate bound to startup authority, with human_approval null in darkmode. Prove the candidate's full tree equals the selected verified snapshot, including intended new files, deletions and modes. A clean candidate alone establishes neither authority nor independent correctness. Ensure there are no active writers. Example read-only commands, with variables populated from verified state:

```bash
git -C "$primary" worktree list --porcelain
git -C "$worktree" rev-parse --path-format=absolute --git-common-dir
git -C "$worktree" symbolic-ref --short HEAD
git -C "$worktree" rev-parse HEAD
git -C "$worktree" status --porcelain=v1 --untracked-files=all
git -C "$worktree" cat-file -t "$base"
git -C "$worktree" cat-file -t "$candidate"
git -C "$worktree" merge-base --is-ancestor "$base" "$candidate"
git -C "$worktree" diff --stat "$base" "$candidate" --
git -C "$worktree" diff --name-status "$base" "$candidate" --
```

Check exit codes. A detached review snapshot can be valid if its exact identity is verified separately; it does not replace checking the assigned task branch and worktree. A clean status does not establish that no ignored/generated files or external dependencies influence the candidate; account for those when material. An unchanged HEAD alone does not establish a stable snapshot if files changed in the meantime. Require known absence of writers; when uncertain use a separately verified stable snapshot and do not accept ambiguous review evidence.

## Patch evidence

Generate the full patch from explicit base and candidate IDs, not an implicit working-tree diff. For example, after reserving a unique evidence path outside the candidate tree:

```bash
git -C "$worktree" --no-pager diff --no-ext-diff --no-textconv --full-index --binary "$base" "$candidate" -- > "$diff_artifact"
```

Verify command success, compute SHA-256 using an available trusted local utility, and record artifact identity and digest. Check changed-file coverage. Supply relevant baseline files or evidence if the reviewer cannot reconstruct them from the patch. Binary changes, submodules, generated files, large diffs and renames may require additional artifacts or targeted review; never pretend a text-only patch proves their content. Split reading into chunks if necessary without omitting files. If independent review requires unavailable capabilities, report BLOCKED and route to the orchestrator.

## Test evidence

Supply commands, working directory/snapshot, tested commit, actual exit status, relevant output or accessible logs, environment prerequisites and skips. If tests ran before committing, establish that the tested content is the committed candidate or rerun appropriate checks with authorization. Label builder-supplied evidence versus orchestrator-reproduced evidence. Record any explicit human exceptions tied to the candidate. A reviewer can evaluate this evidence but cannot claim to have executed the tests. Additional checks may be delegated to the builder or run by the orchestrator in an appropriate authorized environment; if they change the candidate, repeat the selected mode-specific gate and fresh independent review.

## Review record

Keep reports under unique immutable paths, for example `evidence/T003/review-<unique-operation-id>.md`; the canonical state holds the current reference. Record task ID, plan version, task spec hash, full base and candidate IDs, diff digest, reviewer run ID if available, verdict, timestamp and report reference. Use the installed factory contract rather than introducing a separate state schema. Preserve reports that fail validation, clearly marked as historical or unusable, and do not treat them as current approval.
