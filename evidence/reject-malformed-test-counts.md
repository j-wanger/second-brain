---
name: Score zero on malformed test counts
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
The grader accepts only integer, non-boolean test counts with passed at most total; anything else scores zero.

## Sources
- notes/items/arxiv-org-abs-2609-36730.md: valid_behavioral_counts in the grader

## History
- 2026-11-16 b52: created from LibraryDesignBench
