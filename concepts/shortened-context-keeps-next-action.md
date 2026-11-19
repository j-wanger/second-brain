---
name: Judge a meant-to-be-neutral context change by the next action it leaves
aliases: [next-action preservation, action-preserving compression]
kind: process
parent: null
theme: context-engineering
io: {input: "a context change meant to leave behaviour alone and fixed run prefixes", operation: "replay each prefix with the original and the changed context and compare the agent's next action", output: "a per-step sameness score, without a full graded run"}
hubs:
  - {hub: context-budget, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: persist-state-before-context-loss, type: overlaps, why: "shared: a shortened context is judged by the next action it supports; differs: that one says what a compaction summary must hold, this one is a step-level sameness check for any neutral change"}
---
Judge a change meant to leave behaviour alone, such as compressed tool output or a trimmed document, by whether the agent's next action under it matches its action under the original. It is cheap but measures sameness, not quality.

## Implementations
- notes/items/arxiv-org-abs-2607-02911.md: CoACT trains a tool-output compressor on next-action preservation: a compression is kept only if the agent's next action under it matches its actions on the raw output
- notes/items/arxiv-org-abs-2607-02911.md: the note proposes the same check as a pre-screen for neutral-by-design changes such as a rewording or trimmed doc, replaying a fixed prefix instead of a full graded run; it does not fit changes meant to alter behaviour (inferred, untested)
- notes/items/gh-vincentkoc-tokenjuice.md: a rule-based compactor of shell output for agents reports only character savings, never task success or whether the agent acts the same (the case to avoid, unmeasured)

## History
- 2026-11-17 b81: created from CoACT; no idea covered checking a meant-to-be-neutral context change step by step through the agent's next action
- 2026-11-17 b83: refined with tokenjuice; statement unchanged
