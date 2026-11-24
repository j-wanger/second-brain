---
name: Regression-test the whole assembled prompt
aliases: [prompt snapshot test, full-prompt assertion]
kind: process
parent: null
theme: context-engineering
io: {input: "the inputs a prompt builder takes", operation: "assemble the prompt and compare all of it to the expected text", output: "a failing test on any change"}
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
Test prompt assembly by asserting the whole assembled system and user prompt, not substrings, so any change to its structure, formatting or content fails a test instead of passing unseen.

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
