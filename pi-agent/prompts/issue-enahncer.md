---
description: Clarify and improve a GitHub issue or Azure DevOps work item
argument-hint: "[issue URL or ID]"
---

Enhance the existing GitHub issue or Azure DevOps work item: $ARGUMENTS

1. Open the issue using the available tracker tools, or use the issue already identified in the conversation. If the target is missing or ambiguous, ask for its URL. Read the title, description, and relevant comments. Preserve the original intent and constraints.
2. Ask focused questions if the goal, scope, or expected behavior is unclear. Wait for answers before rewriting. Inspect the relevant code and tests; distinguish verified findings from assumptions and ask about any new ambiguities that affect scope.
3. Keep the title if it is already clear; otherwise, replace it with a short, specific title. Write the description in plain language using this structure:
   - **Summary** — What needs to change and why.
   - **Current behavior** — What happens today; for bugs, include known reproduction steps. Omit if not applicable.
   - **Expected outcome and scope** — What should happen and any important boundaries.
   - **Acceptance criteria** — A checklist of observable, testable outcomes.
   - **Code references** — Verified file paths, symbols, or tests that help locate the work. Omit if none are relevant.
4. Update the description and, if improved, the title on the original issue. Leave all other fields unchanged and do not modify code. Report what changed and link to the issue. If you cannot update it, provide the proposed title and description and explain the blocker.

make sure that you write in easy to understand language to make it easy to understand the issue.
