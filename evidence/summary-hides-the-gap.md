---
name: "A plausible summary may stop the agent going back to the source"
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
In one study LLM summaries drew fewer re-reads of opened files than dropping content, which the authors read as the summary satisfying the agent (untested). Pointers and exact excerpts over prose had one small replay's support.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: CliffCompaction's authors read fewer re-reads under LLM summaries as the summary satisfying the agent; the note applies it to briefs and handoffs: paths and exact commands to re-run, not prose summaries of file contents (inferred)

## History
- 2026-11-18 c: demoted from idea summary-hides-the-gap: It is a measured result ('in one study LLM summaries drew fewer re-reads... than dropping content', mechanism 'untested') supporting small-always-loaded-layer's 'index and pointers, not content'.
- 2026-11-19 b169: moved from keep-loaded-context-small to raw-value-summary-key (consolidation): summaries vs dropping or raw excerpts: summary fidelity
