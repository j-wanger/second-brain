---
name: Test the parts of the assembled prompt that matter
aliases: [prompt snapshot test, full-prompt assertion]
kind: process
parent: null
theme: context-engineering
io: {input: "the inputs a prompt builder takes", operation: "assemble the prompt and check the content and structure that matter, by full snapshot, targeted assertions or stable projections", output: "a failing test when a part that matters changes or goes missing"}
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
Test prompt assembly for the content and structure that matter (instructions, task data, roles, escaping, conditional sections, tool definitions) by full snapshot, targeted assertions or stable projections, and check the request actually assembled at the boundary.

## Implementations
- sources/repos/cyrusagents__cyrus.md: a CLAUDE.md testing rule bans partial checks such as toContain on prompts as too weak (unmeasured)
- sources/repos/NousResearch__hermes-agent.md: the rendered system prompt and tools[] for nine surfaces, with clock, OS and paths pinned, are committed; CI fails a stale snapshot and posts token deltas. Unit tests assert message-shape invariants instead (unmeasured)
- sources/repos/langchain-ai__deepagents.md: smoke tests snapshot the rendered system message with a fake model as drift detectors beside kept semantic assertions; focused snapshots per feature, combinations only where features interact, not a full powerset (unmeasured)
- bound: sources/repos/pydantic__pydantic-ai.md: tests assert the outbound request at a send-time hook, since a cassette's frozen recording hides fields live code stopped sending, but snapshot a projection (content blocks, message shape, cache breakpoints), not the whole body, to avoid churn (unmeasured)

## History
- 2026-11-17 f-b121: created from the Cyrus repo study (verifier b121, log 16850: no idea covered regression-testing prompt assembly, so the outcome is new, not a technique of record-harness-version); the technique assert-whole-assembled-prompt is folded in
- 2026-11-22 b176: prompt-render-hash-version attached as technique: second independent source sources/repos/qybaihe__mu.md (second-source pass)
- 2026-11-23 b181: refined with the Hermes Agent repo study; statement unchanged
- 2026-11-24 b182: refined with the Deep Agents repo study; statement unchanged
- 2026-11-24 b182: bound line from the pydantic-ai repo study (assert at the send boundary; pin a projection, not the whole body); statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/2 (sources/owner/2026-11-26-walkthrough-harness-engineering-2-model-output-contracts.md); reviewer-accepted wording (review/harness-engineering-2-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): io.operation; io.output
