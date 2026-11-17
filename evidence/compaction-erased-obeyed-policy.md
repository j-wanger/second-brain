---
name: Compaction made agents break a policy they had obeyed
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Across seven models, a policy obeyed with 0% violation without compaction was broken 30% of the time (pooled) after one compaction and 78% after four; the decay reproduced in three agent frameworks.

## Sources
- notes/items/arxiv-org-abs-2606-22528.md: Sec. 5 Table 2 and Sec. 8 (LangGraph, LangMem, AutoGen, n=20 each); n=27 per cell, one author, no code found; single-call triggers with short summaries

## History
- 2026-11-16 b65: created from the governance-decay (compaction) paper
