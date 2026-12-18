# Factory status — <workflow-id>

- State revision: <verified revision or unknown>
- Workflow status: <canonical status; completed means local verification, not PR delivery>
- Execution mode / actual authority scope: <regular | darkmode; provenance and limits>
- Publication: <not authorized / pending / pushed / blocked / delivered; verified destination, final commit and actual PR URL if any>
- Remediation: <per-task used/limit, originating lineage, blockers and explicit extensions>
- Feature branch / tip: <name and full ID, or not established>
- Plan: <version, manifest SHA-256, orchestrator validation status>
- Verification freshness: <what was actually checked and when>
- Execution: <read-only / yielded / awaiting human / verified live assignments>

## Progress

<integrated required tasks / total required tasks; counts by actual status; cancelled separately>

| Task | Objective | Status | Dependencies / blocker / next action |
| --- | --- | --- | --- |
| <ID> | <title> | <canonical status> | <observed detail> |

## Human review inbox

For each available candidate: task ID, plan/spec identity, absolute worktree, branch, full base and snapshot HEAD/tree IDs, full diff artifact including intended new files, changed files, actual check outcomes and limitations. State that files remain uncommitted for lazygit inspection; candidate ID exists only after the selected gate and orchestrator commit. In darkmode there is no human acceptance inbox; report verified autonomous gates/candidates and current review status instead. If no items, say so. Do not include an inferred acceptance.

## Running or uncertain assignments

<actual run IDs when provided, role, task, verified status or uncertainty; no invented IDs>

## Blockers and pending operation

<unresolved reason, recorded operation identity if any, required human decision or evidence>

## Next safe actions

<eligible actions and explicit gates; whether execution has yielded and what is needed to continue>

## Evidence

<canonical workflow location and relevant artifact references; avoid raw logs>
