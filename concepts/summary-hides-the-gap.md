---
name: A plausible summary stops the agent going back to the source
aliases: [explicit gap over paraphrase, pointers not prose]
kind: principle
parent: small-always-loaded-layer
hubs:
  - {hub: context-budget, role: primary}
  - {hub: missing-information, role: also}
relations:
  - {to: tool-output-states-its-limits, type: overlaps, why: "shared: text that hides its own incompleteness is taken as complete; differs: that one is a tool's returned text stating caps, this one a summary standing in for dropped context"}
---
Applied to shortened context (a compaction summary or handoff): a plausible paraphrase satisfies the agent, so it stops checking the source; an explicit gap sends it back, at the cost of re-reads. Give pointers and exact excerpts, not prose.

## Implementations
- notes/items/arxiv-org-abs-2609-26779.md: CliffCompaction's authors read fewer re-reads under LLM summaries as the summary satisfying the agent; the note applies it to briefs and handoffs: paths and exact commands to re-run, not prose summaries of file contents (inferred)

## History
- 2026-11-17 b81: created from CliffCompaction; a child of small-always-loaded-layer, which says on-request fetch works only if the agent fetches; this adds that a summary suppresses the fetch and an explicit gap triggers it
