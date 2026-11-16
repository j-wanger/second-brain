---
name: Picking mutation operators by past outcomes raised fix requests
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Ordering operators by the past survival and "Please fix" rates of similar code contexts, found by nearest-neighbour lookup, raised survival by over 40% and "Please fix" rate by almost 50% against random selection.

## Sources
- notes/items/arxiv-org-abs-2102-11378.md: Sec. 4.2-4.5; MinHash over millions of labelled past mutants

## History
- 2026-11-16 b25: created from Practical Mutation Testing at Scale
