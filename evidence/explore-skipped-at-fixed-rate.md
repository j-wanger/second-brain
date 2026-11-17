---
name: Fully evaluate skipped candidates at a fixed probability
kind: technique
attached_to:
  - {to: evaluate-some-of-what-the-filter-skips, as: technique}
---
Every candidate a filter discards or stops early is fully evaluated anyway with a fixed probability (default 0.3), and those outcomes are marked as explored so they can feed the filter's lessons.

## Sources
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc Sec. 4.3; probability swept 0 to 0.7

## History
- 2026-11-17 b77: created from EvoAlloc
