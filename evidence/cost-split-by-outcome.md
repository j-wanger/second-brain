---
name: Split every cost metric by resolved and unresolved runs
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Report every cost metric (tokens, calls, time, dollars) split by resolved and unresolved runs, so the cost of a failure sits beside the cost of a success.

## Sources
- notes/items/arxiv-org-abs-2509-09853.md: SWE-Effi summary_stats.json; unresolved attempts cost 2-5x more than resolved ones

## History
- 2026-11-16 b16: created from SWE-Effi
