---
name: Report a component's per-query wins and losses, not only the net
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Split a component's effect against its baseline per query into benefit (it solves, the baseline misses) and tax (the reverse), and report both counts beside the net, so a trade of wins for losses shows.

## Sources
- notes/items/arxiv-org-abs-2610-34073.md: per-query comparison of each memory system with raw retrieval, Sec. 4.1

## History
- 2026-11-16 b40: created from Memory Tax
