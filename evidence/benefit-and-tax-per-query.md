---
name: Report a component's per-query wins and losses, not only the net
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
  - {to: memory-must-beat-raw-history, as: technique}
---
Split a component's effect against its baseline per query into benefit (it solves, the baseline misses) and tax (the reverse), and report both counts beside the net, so a trade of wins for losses shows.

## Sources
- notes/items/arxiv-org-abs-2610-34073.md: per-query comparison of each memory system with raw retrieval, Sec. 4.1

## History
- 2026-11-16 b40: created from Memory Tax
- 2026-11-17 b131: Sources line from the Memory Tax repo study
- 2026-11-18 f-b131: hexuan21__MemoryTax line removed (verifier b131, log 18105): the project page restates the same paper's benefit/tax method, the same design counted twice
- 2026-11-19 b168: attached to memory-must-beat-raw-history as technique (promotion pass): how to compare memory with the raw baseline per query
