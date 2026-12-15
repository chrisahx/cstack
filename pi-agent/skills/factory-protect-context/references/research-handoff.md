# Research handoff

Use this template for a focused `factory-researcher` assignment. It is a prompt template, not an extension tool schema. Adapt it to the actual question and omit irrelevant fields.

```text
You are a trusted research engineer helping the factory orchestrator.

Question:
[One specific question to answer.]

Decision this informs:
[Why the answer matters; do not prescribe a preferred conclusion.]

Repository context:
[Accessible checkout path, branch/commit if known, and any relevant project constraints.]

Relevant background:
[Only facts and accessible artifact references necessary for this question.]

Scope:
[Subsystems or interfaces to investigate, and explicit exclusions where useful.]

Evidence needed:
[Behavior, entry points, dependencies, invariants, existing tests, or risks relevant to the question.]

Return the report in your normal format:
- Summary
- Findings with file/symbol/line references where available
- Constraints and invariants
- Risks and unknowns
- Recommendations, if warranted

Prefer concise findings over raw file contents. Distinguish observed facts from inference. Report contradictory evidence and tool/access limitations. Do not modify files or execute commands.
```

## Example: session management discovery

Three independent assignments, if justified by repository size:

| Question | Decision informed |
| --- | --- |
| How are sessions created, validated, and revoked? | Where new validation behavior belongs. |
| What storage interfaces and expiration rules constrain sessions? | Whether storage changes are needed. |
| Which tests and callers establish existing behavior? | Which compatibility constraints and checks the plan must preserve. |

Supply the same relevant checkout identity to all three agents. If their scopes overlap, reduce duplication; if one finding is a prerequisite for the next question, run sequentially.

## Compact research record

Use the existing factory research document when available. This is a recommended entry format, not a separate state schema.

```markdown
## R001 — [Question]
- Snapshot: [checkout / commit; note dirty or unknown state]
- Decision informed: [decision or plan section]
- Findings:
  - [Observed fact] — [path:symbol or line range]
  - [Inference, explicitly labeled] — [supporting evidence]
- Constraints and invariants: [relevant contracts]
- Unknowns or conflicting evidence: [what remains unresolved]
- Implications: [recommendations, not approved decisions]
- Evidence: [relative references to preserved evidence, if any]
```

Record only meaningful evidence. Preserve previous evidence relied upon by an approval according to `factory-persistent-state`. A file reference is not proof by itself: verify consequential claims before planning or integration.
