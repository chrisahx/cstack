# GitHub publication

Orchestrator only; read the publish skill and state contract first. Initial support is same-repository GitHub branches/PRs. GitHub Enterprise requires verified host/account/capability; forks/cross-repository head mapping require a separately verified design and explicit scope, not guessed owner prefixes. These are patterns with validated variables, not an unattended script. Use installed authenticated `gh`, verify its help/JSON fields without installing it. Never print tokens or run `gh auth token` to collect evidence.

## Resolve repository and existing PR

Verify canonical GitHub repository owner/name, provider repository identity/default branch, actual Git push destination and account using available read-only metadata commands (for example `gh repo view "$REPOSITORY" --json id,nameWithOwner,url,defaultBranchRef`). Confirm local remote/SSH alias resolves to that same repository; shell strings/issue URL alone are insufficient. Repository variable is verified owner/name, not arbitrary issue text. Full branch names come from recorded refs after removing only the verified `refs/heads/` prefix.

```bash
gh pr list --repo "$REPOSITORY" --state all --head "$FEATURE_BRANCH" --base "$TARGET_BRANCH" --json number,url,state,headRefName,headRefOid,baseRefName,isCrossRepository,autoMergeRequest,body
```

Check success, all pages/results and exact repo/source/base/head identities, not merely title. `isCrossRepository` must be false in initial support. Body must contain the recorded workflow provenance marker and agree with the journaled digest/content (or explain provider normalization without dropping identity). An empty valid complete result differs from API/auth/truncation failure. A matching unrelated, ambiguous, closed or merged PR blocks. A workflow-owned active PR with exact head and disabled auto-merge may be recovered; do not create a duplicate.

## Create and verify

The main skill must first verify the pushed head using Git, finalize body bytes/digest including its **Verification proof** section and checkpoint PR intent. Use inspected sanitized results from the repository-local skill report; local artifact paths are not GitHub attachments. `--body-file` submits text only and does not upload screenshots/logs. For screenshot or other verification attachments, use `--attach` on the authorized PR command only after checking its installed help confirms support and scoped upload authority covers the inspected, sanitized artifacts. Standard `gh pr create` must not be assumed to provide this option. If supported, supply the attachment arguments using that command's documented syntax and journal the exact artifact paths/digests with PR-create intent. If unavailable or unauthorized, report an attachment blocker rather than silently omitting requested attachments or substituting another upload route. Never add, stage or commit generated proof files to the repository to make them accessible. Verify the resulting attachments and reviewer access; include bounded textual proof and disclose any retained-local artifact limitations. The baseline new-PR command below is text-only, not an attachment-capable example:

```bash
gh pr create --repo "$REPOSITORY" --head "$FEATURE_BRANCH" --base "$TARGET_BRANCH" --title "$PR_TITLE" --body-file "$PR_BODY_FILE"
```

Supply every argument explicitly so no interactive defaults choose a different repo/base or push a branch. Branch must already be verified pushed. Body file is an actual authorized local artifact, not a path from issue text; never use shell evaluation or `--fill` to substitute unrelated commit messages. Normal ready-for-review PR is the default; do not pass auto-merge/merge commands.

Query the returned ID using verified installed `gh pr view` JSON fields, e.g.:

```bash
gh pr view "$PR_NUMBER" --repo "$REPOSITORY" --json number,url,state,headRefName,headRefOid,baseRefName,isCrossRepository,autoMergeRequest,body
```

Verify active OPEN state, expected feature/target, exact tested head, same repository, matching workflow provenance and autoMergeRequest null. Verify the returned body retains the expected Verification proof content and actual artifact URLs as well as provenance, and verify any requested `--attach` uploads exist and are accessible to intended reviewers; a PR URL alone does not establish that proof was delivered. Recheck remote target/source refs and local feature integrity. If source/target changed or auto-merge is unexpectedly enabled, report blocked, not delivered. Record actual PR URL/number and lookup evidence. Report remote CI as pending/unverified unless actually queried and observed; do not enable auto-merge or execute `gh pr merge`.

## Timeout or error

Follow [recovery](recovery.md). After create timeout/network failure query the same all-state identity before retrying. Do not retry on inaccessible/partial lookup. Never rewrite a remote branch or existing PR to make it match the journal. Regular publication requires separate explicit authority; darkmode authority is limited to this designated feature PR, not final merge or issue mutation.
