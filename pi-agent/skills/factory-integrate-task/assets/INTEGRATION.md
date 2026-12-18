# Integration report — <task-id> / <operation-id>

## Identity
- Workflow / state revision:
- Task ID / specification SHA-256:
- Validated plan version / manifest SHA-256 / validation evidence:
- Execution mode / actual authority / selected human or autonomous gate:
- Verified snapshot tree / exact snapshot-to-candidate mapping:
- Independent PASS report reference:
- Reviewed base commit:
- Reviewed candidate commit:
- Reviewed patch artifact / SHA-256:
- Target feature ref / original full tip:
- Task worktree / branch:
- Scratch worktree:

## Preconditions and stale-base assessment
- Verified dependencies and integrated commits:
- Repository, branch, candidate and writer identity checks:
- Exact touched path preimage comparison:
- Semantic compatibility / conflicts:
- Pending operation record:

## Prepared integration
- Staged tree / exact tree-delta comparison:
- Prepared commit / sole parent / tree:
- Commit provenance and hook outcomes:
- Unexpected changes (if any):

## Combined verification
| Command or check | Tested commit / environment | Actual result / exit code | Evidence / limitation |
| --- | --- | --- | --- |
| | | | |

- Skips and explicitly authorized exceptions (reference actual authorization):
- Residual risks:
- Target ref and primary checkout after advancement:
- Required primary-checkout verification:

## Outcome
- Result: VERIFIED_INTEGRATION / BLOCKED / UNRESOLVED_OPERATION
- Integrated commit (only if verified):
- Actual observed feature tip:
- Canonical task status / state revision:
- Operation outcome and evidence reference:
- Dependency eligibility (orchestrator recomputes):

## Cleanup (subsequent immutable record if performed later)
- Scratch worktree: retained / removed / not created; evidence and reason:
- Builder worktree: retained / removed; evidence and reason:
- Task branch and reviewed object retention:
- Outstanding cleanup operations or blockers:

## Next safe action
- <next safe action>
