---
name: A merge script reading the combined status logged failed merges as green
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A merge script read the combined CI status after a re-run and logged four failed merges as green.

## Sources
- notes/items/arxiv-org-abs-2610-28683.md: one company; the note's fix is to judge named jobs per attempt

## History
- 2026-11-16 b43: created from the merge-gate evidence case study (Who Approved This?)
