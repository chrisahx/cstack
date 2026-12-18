# Factory implementation validation

## Scope and limitations

The repository now contains the regular-mode baseline, v3 mode/authority/state contract, issue-intake instructions, autonomous task gates and bounded remediation, final GitHub/Azure DevOps publishing/recovery skill, and usage documentation. This is an **instruction/configuration implementation**, not a new executable orchestration engine.

Checks below are not proof that an agent obeys the instructions, that hosting-provider flags work with every CLI version, or that a real remote workflow is safe. No independent reviewer/subagent interface, authenticated `gh`/`az` environment or authorized live smoke-test destination was available in this implementation session. End-to-end regular/darkmode workflows, real issue retrieval, live PR creation, remote CI/policy handling and provider timeout/eventual-consistency recovery were **not run**. They remain release-validation limitations, not passing tests or waived factory gates.

Changes were made directly to this checkout as configuration/documentation work, not by executing the factory on this feature. No factory workflow, genuine task approval, independent PASS, integration or publishing result has been fabricated. The installer and installed user configuration were not changed/deployed. No product-repository commit, push or PR was created. Disposable test repositories are the only places where Git commits/pushes occurred.

## Automated checks

Run from the checkout with Python 3 and Git:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
git diff --check
```

The cross-platform equivalent test command is `python3 -m unittest discover -s tests -v` (Windows: `py -3 ...`). Bytecode suppression is optional. The suite uses standard-library Python only; no runtime/installer dependency was added. POSIX hook/path/Bash fixtures are explicitly skipped on native Windows.

- `tests/test_factory_contract.py`: static assertions on templates, mode/gate/scheduler/publication instructions, valid JSON/frontmatter/links and documentation. These check presence/consistency, not agent decisions or executable authorization enforcement.
- `tests/test_factory_git.py`: actual disposable Git operations proving alternate-index capture preserves HEAD/index, binary patch reconstruction, unusual literal paths/modes, human/staged-only change detection, exact candidate tree/sole parent, revision scope, hook-mutation detection, explicit-ref push, read-only remote recovery identity and non-fast-forward rejection. No real hosting provider is contacted.
- `tests/test_factory_provider_recipes.py`: actual documented command lines executed against recording `gh`/`az` stubs with sanitized response fixtures. Checks explicit repo/org/project/head/base, literal untrusted title/body boundaries, all-state lookup and Azure automation-disabled flags. It does **not** implement/test the agent's PR eligibility, issue interpretation, auth, pagination, recovery decisions or real CLI compatibility.
- `tests/fixtures/providers.json`: synthetic GitHub/Azure issue/PR responses, including malicious-looking issue text. Never real issue content or credentials.

## Observed development evidence

Instruction edits use static contract red/green checks; this is not behavioral test-first proof for an LLM. No artificial failing Git/provider implementation was created.

| Increment | Observed result |
| --- | --- |
| Regular baseline contract before port | 6 tests, 4 expected failures: old committed handoff/plan gate, missing snapshot reference and explicit migration guidance. |
| After selective factory baseline port | Same 6 checks passed. |
| v3/default/mode contract before changes | 9 tests, 3 expected failures: v2 template, missing darkmode entry and task gate/budget fields. |
| After mode/state/prompt changes | Same 9 checks passed. |
| Issue intake contract before reference/routing | 11 tests, 2 expected failures: missing intake reference and orchestrator routing. |
| After intake/master workflow changes | Same 11 checks passed. |
| Autonomous gate contract before task/review/integration changes | 14 tests, 5 failures including subtests: missing mode-specific gates, neutral mode exclusion and snapshot route. After edits one wording mismatch (`before dispatch`) remained; corrected the instruction to make ordering explicit. |
| Gate and publish contracts before publishing skill | 16 tests, 2 expected failures for missing publishing skill/provider/recovery references; gate checks were green. |
| After publishing references plus Git/stub characterization checks | Full 26-test suite passed on Linux. Git/stub checks were added after instruction editing; they are primitive/recipe validation, not a new executable factory red/green cycle. |
| Final documentation contract before this evidence artifact | 19 contract tests, 2 expected failures: missing validation link/artifact. |

A final review added a regression assertion for GitHub metadata lookup: it exposed an incorrect `gh repo view --repo` example, which was corrected to the positional repository form. This is a static CLI-contract correction, not a live `gh` compatibility test.

Final local result: **29 tests passed on Linux**, with no skips; `git diff --check` passed. Do not treat historical intermediate results as current snapshot verification of a future change.

## Plan case traceability

Every case from [the plan](factory-darkmode-plan.md) is listed below. **Static** means corresponding rules/templates were checked/reviewed, not that the whole behavioral case executed. **Primitive** and **stub** mean the narrow Git/argument operation described above actually ran. All live agent/provider outcomes remain not run.

| Plan case | Evidence and remaining limit |
| --- | --- |
| T001-TC01 | Static: RegularBaselineTests.test_planning_has_no_human_approval_pause. Live scheduling not run. |
| T001-TC02 | Static builder contract; primitive: GitProtocolTests.test_snapshot_preserves_head_index_and_uncommitted_files and test_binary_patch_reconstructs_full_tree. Live handoff not run. |
| T001-TC03 | Primitive: test_human_edit_and_staged_only_content_are_detectable, test_candidate_exact_tree_parent_and_revision_scope, test_hook_mutation_and_existing_commit_recovery_identity; static snapshot gate. Live acceptance routing not run. |
| T001-TC04 | Static: test_no_silent_legacy_migration and v3 migration procedure. No real workflow migrated. |
| T002-TC01 | Static: ModeContractTests.test_state_defaults_fail_closed and entry instructions. Live initialization not run. |
| T002-TC02 | Static: test_mode_entry_and_resume_are_explicit, status/authority fields. Actual request capture not run. |
| T002-TC03 | Static mode immutability/resume rules; no runtime mode-switch/recovery exercise. |
| T002-TC04 | Static entry read-only and untrusted-data rules. Actual agent refusal/authorization behavior not run. |
| T002-TC05 | Static schema/template/migration checks; unsupported-schema and migration execution not run. |
| T003-TC01 | Static intake rules; stub: ProviderRecipeTests.test_issue_read_recipes_use_explicit_identity. No live retrieval/interpretation. |
| T003-TC02 | Static independent issue/code-host identities; cross-provider live workflow not run. |
| T003-TC03 | Static preflight/blockers; stub verifies explicit org/project arguments. Missing-auth/destination decision behavior not run. |
| T003-TC04 | Static trust boundary; stub tests preserve literal malicious-looking title/body arguments. Agent prompt-injection resistance is not established by this check. |
| T003-TC05 | Static immutable issue capture/replan rules; real changing issue not run. |
| T004-TC01 | Static: AutonomousGateTests.test_build_review_integration_all_select_mode_gate and task fields; primitive exact tree commit. Actual autonomous gate persistence/review dispatch not run. |
| T004-TC02 | Static selected gate/PASS binding and full-tree verification rules. Live stale-PASS rejection/integration not run. |
| T004-TC03 | Static full-patch fresh review and remediation counter rules; primitive revision retains original-base scope. Builder remediation/reviewer loop not run. |
| T004-TC04 | Static three-assignment monotonic counter, lineage and resume rules. No executable scheduler/counter engine exists to run this policy automatically in tests. |
| T004-TC05 | Static BLOCKED vs FAIL, stop, missing runtime and no-waiver rules; actual agent stopping/dispatch not run. |
| T004-TC06 | Static paired gate rules and baseline tests; primitive regular snapshot checks. Full regular workflow not run. |
| T004-TC07 | Primitive hook mismatch and read-only existing commit identity checks; static journal reconciliation. Actual orchestrator crash recovery not run. |
| T005-TC01 | Static publish eligibility; primitive explicit commit/ref push to temporary bare repo; stub provider create/view arguments. Real PR not created. |
| T005-TC02 | Static regular-no-authority and final-check/gate eligibility. No real negative provider-write attempt. |
| T005-TC03 | Primitive read-only remote ref recovery; static all-state PR recovery/table. Provider create timeout/eventual consistency not run. |
| T005-TC04 | Primitive non-fast-forward push rejected and remote preserved; static collision/destination/target rules. Provider collision decisions not run. |
| T005-TC05 | Static missing access/secret/policy blockers. No credential/secret scanner or server policy claim. |
| T005-TC06 | Stub Azure automation-disabled flags and GitHub create without merge; static unmerged/CI/issue rules. Actual server automation not run. |
| T005-TC07 | Static local completed vs delivery and resume rules. Actual interrupted delivery workflow not run. |
| T006-TC01 | README and regular contracts checked; documented full workflow smoke test not run. |
| T006-TC02 | README and darkmode contracts checked; both-provider end-to-end smoke tests not run. |
| T006-TC03 | Static documented stop/resume/mode/budget rules plus primitive recovery identity. Agent restart and PR recovery not run. |
| T006-TC04 | ResourceTests validate links/frontmatter/JSON/schema references and all 32 unique plan IDs with explicit limitations. |

## Remaining validation before relying on unattended execution

1. Review the complete source changes, then explicitly deploy the reviewed configuration and reload/restart Pi/subagent runtime. Editing this checkout does not alter installed skills. Do not run installers from main expecting unmerged checkout changes to appear there.
2. In an authorized disposable repository, run a small regular workflow and verify lazygit handoff before commit, real acceptance mapping, fresh independent review and local-only integration.
3. Run separately authorized GitHub and Azure DevOps darkmode smoke tests with actual CLI versions/accounts: issue reads, independent FAIL/fix/PASS, retry exhaustion, interruption/resume, final checks, correct pushed ref and unmerged PR without automation. Record actual commands/versions and case evidence.
4. Exercise credential failures, partial provider lookup, moved target/source and create-timeout recovery without duplicates. Do not claim fixture success proves these behaviors or retry an uncertain remote mutation just to complete testing.
5. No C# changed; CodeHealth is not applicable to this configuration/Python-test change. No independent review verdict is claimed for this implementation.
