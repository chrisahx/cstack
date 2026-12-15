# TDD evidence — <task or change>

## Contract and baseline
- Scope / supplied specification identity (if any):
- Test infrastructure and safe environment:
- Baseline command, actual result, and pre-existing failures:

## Case coverage
| Case ID | Requirement / criterion | Test file and symbol | Evidence / cycle | Final observed result |
| --- | --- | --- | --- | --- |
| <stable ID> | <criterion> | <path:symbol> | <cycle or already-satisfied / post-implementation / manual / not applicable / blocked> | <actual outcome> |

Account for every required case; preserve approved IDs and expectations. Explain added cases separately. A passing result is not proof of test-first development.

## Observed cycles
Repeat per focused cycle or cohesive parameterized group:
- Cycle / case IDs:
- Red: exact command, working directory, exit result, observed failure reason, and evidence reference if available; distinguish assertion failure from missing-API compilation.
- Green: implementation summary, exact command and observed result:
- Refactor: change or none, affected/regression commands and actual results:

## Final verification and limitations
- Required build/regression/check commands, tested content identity, and actual results:
- Cases already satisfied or tested only after implementation:
- Added cases and rationale:
- Non-applicable work and rationale:
- Exceptions: affected cases/checks, actual authorization reference, alternative verification and residual risk:
- Blockers, missing evidence, failures, and checks not run:

Do not invent command history or red evidence. In the factory, include this information in the builder report or return an authorized artifact reference; only the orchestrator persists central workflow evidence.
