---
name: Stop testing once ability error is below the gap between neighbouring models
kind: technique
attached_to:
  - {to: stop-repeats-on-the-decision, as: technique}
---
In adaptive testing, stop once the ability estimate's standard error drops below the average ability gap between neighbouring leaderboard models; for one model this took about 20 to over 80 items.

## Sources
- notes/items/arxiv-org-abs-2509-11106.md: Fluid Benchmarking, section 6, a demo only

## History
- 2026-11-17 b79: created from Fluid Benchmarking; the stop target is the precision needed to rank neighbours
