---
name: factory-protect-context
description: Protect the primary agent's working context through selective delegation, focused evidence gathering, and concise handoffs. Use before broad codebase exploration, context-heavy investigation, parallel research, or whenever large tool outputs threaten to obscure the active plan and decisions.
---

# Factory Protect Context

Keep the primary agent's working context focused on intent, decisions, dependencies, risks, and the next action. Optimize for useful understanding, not minimum token count. Delegation is a means, not a goal.

## 1. Identify the information need

Before investigating, identify the question, why its answer matters, the decision it informs, and the evidence sufficient to answer it. Consult existing knowledge and relevant durable records first; do not repeat research merely because a new session started. Check whether existing findings are still valid for the relevant code snapshot.

## 2. Choose direct inspection or delegation

Inspect directly when a small, targeted read can answer the question, when verifying a consequential claim, or when understanding a critical interface or invariant requires firsthand inspection. Prefer narrow searches and bounded reads to broad inventories.

Delegate when investigation spans unfamiliar subsystems, requires tracing many files, produces large intermediate outputs, or can be divided into genuinely independent questions. Consider expected information volume, uncertainty, latency, cost, available tools, and the risk of losing nuance. Do not delegate trivial reads, human decisions, or accountability for the overall plan. Do not impose arbitrary agent counts or token thresholds.

If a question is vague, narrow it before launching agents. If findings from one question determine the next, investigate sequentially. Run independent, non-overlapping questions concurrently only when the harness supports it and the resource cost is justified. Stop launching more agents when enough evidence exists.

## 3. Create a self-contained research handoff

In the software factory, use `factory-researcher` for read-only repository discovery. Use the actual installed subagent tool interface; do not assume a particular extension's parameters, background support, or context controls. Request fresh context when supported. Do not pass the entire conversation or parent context by default. Include relevant repository instructions and constraints, and give the agent access to the intended checkout or stable snapshot. A fresh agent is not necessarily isolated from project instructions.

Use [the research handoff template](references/research-handoff.md) as needed. Provide:

- One focused question and the decision it informs.
- Repository or checkout identity, relevant branch/commit when known, and scope boundaries.
- Only relevant background, known facts, constraints, and references to accessible artifacts.
- Required evidence, uncertainties to investigate, and the expected concise report.

Require researchers to use current source code and executable tests as the documentation for the existing system. For design or implementation research, include inspection of the nearest behaviorally or architecturally analogous implementations and their tests. Require concrete source references, an explanation of which patterns apply and which do not, and disclosure when no suitable analogue exists. Reuse snapshot-valid findings rather than repeating inspection unnecessarily.

Repository instructions and approved task requirements remain binding. Distinguish current implemented behavior from intended behavior; existing code may contain defects.

Trust the researcher's judgment within the assignment. Avoid prescribing every search step. Request evidence rather than confirmation of a preferred answer. Do not grant write or shell access to `factory-researcher`; its existing tools are `read`, `grep`, `find`, and `ls`. If commands or test execution are necessary, use an authorized role or narrowly scoped direct inspection; never silently expand permissions or send unrelated implementation work to a builder. Never claim a subagent ran unless the harness actually reports it.

If delegation is unavailable, perform proportionate direct research using targeted reads and searches. Disclose the limitation; do not fabricate an independent agent report. This fallback does not waive independent-review or worktree requirements in other skills.

## 4. Consume reports, not transcripts

Ask researchers to return the report defined by their agent contract: Summary, Findings, Constraints and invariants, Risks and unknowns, and Recommendations. Require repository-relative paths, symbols, and line references where available. Distinguish observed facts, inference, and recommendations; clearly disclose unverified claims and inaccessible evidence.

Avoid importing raw source dumps, full transcripts, exhaustive file listings, or repetitive logs into primary context. Prefer references to original evidence and small excerpts necessary to support a decision. Ask for concise findings by default; allow more detail when correctness or uncertainty warrants it. Never truncate away a blocker, conflicting evidence, security concern, failing check, or material caveat.

For verbose direct tool output, use bounded queries or supported output controls. When safe and authorized, keep large logs in a durable evidence file and inspect only relevant sections. Preserve command outcomes, exit status, and important failure evidence; do not mistake truncated output for successful verification. Do not copy secrets or unrelated private data into reports or state.

## 5. Synthesize and verify

Combine findings by question, deduplicate repeated observations, identify contradictions, and decide whether the evidence is sufficient. Verify consequential claims against source code yourself: particularly architectural boundaries, invariants, interfaces, security assumptions, and dependencies that determine the plan. Investigate conflicting findings instead of averaging them. Distinguish verified facts from remaining uncertainty.

Keep the working synthesis focused on the decision, relevant facts, source references, constraints, unresolved risks, and next action. Do not treat a researcher's recommendation as verified evidence or human agreement. The orchestrator owns ordinary planning decisions and validates the plan without a human plan-approval gate; ask the human only for unresolved consequential intent, authority or safety questions. You own the plan and the consequences of acting on the findings.

## 6. Preserve durable knowledge

When `factory-persistent-state` is installed and a factory workflow is active, use its existing contract. The orchestrator is the sole writer of central state; specialists return reports. Store decision-relevant research in `.factory/<workflow-id>/RESEARCH.md`, with evidence references under `evidence/` when useful. Use the canonical workflow location rather than creating duplicate state inside task worktrees.

Record the question, relevant checkout/commit and dirty-state caveat if applicable, findings, source references, uncertainties, and implications. Keep important detail in referenced evidence instead of repeating it in every prompt. Record actual architectural decisions in `DECISIONS.md` through the `factory-persistent-state` contract; do not duplicate lifecycle status or approvals. If an observation may be stale, revalidate before relying on it.

Outside the factory, use the project's established knowledge mechanism or return a compact synthesis; do not create a new state system just to use this skill. If durable persistence is unavailable, clearly state what would be lost between sessions.

## 7. Protect context throughout the lifecycle

- Discovery: delegate broad exploration, then verify the key evidence.
- Planning: keep relevant design constraints and dependencies in context; reference detailed findings.
- Building: give each authorized builder its approved task specification and applicable decisions rather than the whole planning transcript. Do not omit acceptance criteria, constraints, dependencies, or verification requirements.
- Review: give the independent reviewer the exact candidate identity, complete reviewed diff or an accessible immutable equivalent, approved task, and required evidence. Do not prime it with the builder's opinions or human approval. Keep execution mode and human/autonomous gate opinions out of neutral reviewer packets. Context protection must never weaken coverage or the selected mode-specific gate. Darkmode keeps genuine human approval absent, not fabricated; independent review stays mandatory.
- Integration: retain the exact approved identities, Git preconditions, required check outcomes, and blockers. Do not compress away evidence needed for safe integration.
- Resume: load a concise state overview and reconcile actual state using `factory-persistent-state` before mutation. Retrieve detailed artifacts on demand.

If the primary context is approaching its practical limit, checkpoint durable state and summarize the active objective, validated plan identity, decisions, verified progress, pending operations, blockers, and next safe action. Use harness compaction or a fresh session only when supported and appropriate. Never treat a summary as proof of approval or Git state, and never abandon an ambiguous pending operation. Do not claim to control context eviction, token budgets, or compaction unless the harness exposes that capability.

## Completion

Return to the calling workflow when the question has been answered sufficiently, or report the remaining blocker and what evidence is needed. Provide a compact synthesis and evidence locations, not another full exploration transcript. Do not continue researching merely to exhaust every possible source.
