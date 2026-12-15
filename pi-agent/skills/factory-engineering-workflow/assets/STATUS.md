# Factory status — <workflow-id>

- State revision: <verified revision or unknown>
- Workflow status: <canonical status>
- Feature branch / tip: <name and full ID, or not established>
- Plan: <version, manifest SHA-256, approval status>
- Verification freshness: <what was actually checked and when>
- Execution: <read-only / yielded / awaiting human / verified live assignments>

## Progress

<integrated required tasks / total required tasks; counts by actual status; cancelled separately>

| Task | Objective | Status | Dependencies / blocker / next action |
| --- | --- | --- | --- |
| <ID> | <title> | <canonical status> | <observed detail> |

## Human review inbox

For each available candidate: task ID, plan/spec identity, absolute worktree, branch, full base and candidate IDs, diff access, changed files, actual check outcomes and limitations. If no items, say so. Do not include an inferred acceptance.

## Running or uncertain assignments

<actual run IDs when provided, role, task, verified status or uncertainty; no invented IDs>

## Blockers and pending operation

<unresolved reason, recorded operation identity if any, required human decision or evidence>

## Next safe actions

<eligible actions and explicit gates; whether execution has yielded and what is needed to continue>

## Evidence

<canonical workflow location and relevant artifact references; avoid raw logs>
