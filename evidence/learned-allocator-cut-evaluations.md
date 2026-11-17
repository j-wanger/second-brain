---
name: A learned evaluation allocator cut full evaluations and widened search
kind: finding
attached_to:
  - {to: evaluate-some-of-what-the-filter-skips, as: evidence+}
---
With exploration of skipped candidates, a learned allocator needed 59-82% fewer full evaluations and 61-89% fewer tokens to reach the baseline's final score, scored 8.7-12.0% higher at equal budget, and made 124 vs 75 and 302 vs 150 proposals.

## Sources
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc, two benchmarks, five seeds; the initial strategy comes from 50 baseline cases whose cost is excluded; no public code

## History
- 2026-11-17 b77: created from EvoAlloc
