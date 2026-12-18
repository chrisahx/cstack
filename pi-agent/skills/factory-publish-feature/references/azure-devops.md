# Azure DevOps publication

Orchestrator only; read the publish skill and state contract first. Initial support is same-repository Azure Repos on dev.azure.com. Verify installed Azure CLI/DevOps capability and authenticated account without exposing credentials. Do not install extensions, log in, change global defaults or guess support for legacy/on-premises hosts. Verify current CLI help/flags and response shape before executing these patterns.

## Resolve repository and existing PR

Record explicit canonical organization URL, project identity and repository ID; verify against actual Git push URL and provider metadata (for example `az repos show --repository "$REPOSITORY_ID" --organization "$ORG_URL" --project "$PROJECT" --output json`). Distinguish GUID and display name using returned metadata. Validate default branch/target, policies and write capability. An Azure work-item source does not prove code-host destination.

PR APIs return full refs; CLI create/list accept branch names. Derive branch names by removing only the verified `refs/heads/` prefix, retaining slashes. Query all-state PRs for the exact identity and verify returned repository/project/org as well as full source/target refs:

```bash
az repos pr list --repository "$REPOSITORY_ID" --organization "$ORG_URL" --project "$PROJECT" --source-branch "$FEATURE_BRANCH" --target-branch "$TARGET_BRANCH" --status all --output json
```

Check success, pagination/completeness and exact identity/provenance, not title alone. A workflow-owned active PR with lastMergeSourceCommit.commitId equal to the tested head and no autoCompleteSetBy may be recovered after full source/target/description checks. Ambiguous/unrelated/abandoned/completed PRs or differing head block; do not silently reuse or create a duplicate. Missing commit/policy fields require additional verified read-only detail, not assumed correctness.

## Create and verify

The main skill verifies the already-pushed exact feature commit and persists PR intent/body digest first. Read the bounded body artifact via an authorized file tool and pass its contents as a literal argument (PR_DESCRIPTION), not shell-evaluated text or an assumed @file flag. Organization/project/repository/source/target must be explicit, not global defaults:

```bash
az repos pr create --repository "$REPOSITORY_ID" --organization "$ORG_URL" --project "$PROJECT" --source-branch "$FEATURE_BRANCH" --target-branch "$TARGET_BRANCH" --title "$PR_TITLE" --description "$PR_DESCRIPTION" --auto-complete false --squash false --transition-work-items false --delete-source-branch false --open false --draft false --output json
```

Do not pass completion, policy bypass or automatic work-item transition flags. Do not add/close/update work items from general publishing authority. Use a plain related-issue URL in the description rather than inferred cross-provider automation.

Query the returned ID using verified current syntax:

```bash
az repos pr show --id "$PR_ID" --organization "$ORG_URL" --output json
```

Verify active status, canonical organization/project/repository ID, full sourceRefName/targetRefName, actual remote source at the tested commit, returned lastMergeSourceCommit when available, description/workflow marker, non-draft status and absent autoCompleteSetBy. Inspect completion settings for unexpected auto-complete/issue-transition automation. An API artifact `_links.web.href` or independently verified canonical web URL identifies the actual PR; do not claim a guessed URL as verified delivery. Recheck target/source/local integrity after the response. Changed refs, enabled auto-complete or incomplete identity proof block; no final merge, PR completion update or automatic policy bypass.

Report CI/policy results honestly; creation is not a passed pipeline. Record PR ID/URL, exact identity and evidence before marking delivered. On timeout/error use [recovery](recovery.md), querying all states by exact source/target/repository before retrying. Never modify remote resources just to match stale state.
