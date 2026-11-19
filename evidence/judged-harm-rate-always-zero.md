---
name: A judged harmful-memory rate read 0 in every condition
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A model-judged harmful-memory rate was 0 in every condition of a memory benchmark, so it told nothing about which memory hurt.

## Sources
- notes/items/arxiv-org-abs-2608-20664.md: results section; no bound reported beside the zeros

## History
- 2026-11-16 b18: created from DreamBench-SWE
- 2026-11-19 b170: moved from small-gaps-need-intervals to zero-count-bounds-the-rate (consolidation): a zero reported with no bound in every condition is the case the zero-count-bounds-the-rate technique addresses; b18 first attached it there, and the 2026-11-18 demotion only retargeted it
- 2026-11-19 f-b170: verifier b170 (log 22917): moved back from zero-count-bounds-the-rate to small-gaps-need-intervals; it never applies or tests the 3/n bound, and a finding attaches to a technique only when it measures how well that technique works
