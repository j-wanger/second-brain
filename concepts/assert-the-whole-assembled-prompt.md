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

## History
- 2026-11-17 f-b121: created from the Cyrus repo study (verifier b121, log 16850: no idea covered regression-testing prompt assembly, so the outcome is new, not a technique of record-harness-version); the technique assert-whole-assembled-prompt is folded in
- 2026-11-22 b176: prompt-render-hash-version attached as technique: second independent source sources/repos/qybaihe__mu.md (second-source pass)
- 2026-11-23 b181: refined with the Hermes Agent repo study; statement unchanged
