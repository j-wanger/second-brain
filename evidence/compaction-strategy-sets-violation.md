---
name: Compaction strategy set how often a dropped rule was broken
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Violation after compaction was 38% with recency truncation, 36% hierarchical, 26% with an LLM summary, and 0% with head_tail, which keeps the oldest turn.

## Sources
- notes/items/arxiv-org-abs-2606-22528.md: Sec. 5 strategies; the policy sat in the oldest turn

## History
- 2026-11-16 b65: created from the governance-decay (compaction) paper
