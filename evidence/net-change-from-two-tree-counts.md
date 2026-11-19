---
name: Compute a net line change from two full-tree counts
kind: technique
attached_to:
  - {to: state-the-score-definition, as: technique}
---
Count lines in the base tree and in the current tree and subtract, rather than summing per-commit diffs, which can drift from a tree count when an edit reclassifies untouched lines.

## Sources
- notes/items/gh-boyter-scc.md: the note's recommendation; the drift mechanism is inferred

## History
- 2026-11-16 b11: created from the scc study
- 2026-11-19 b169: moved from check-the-scoring-instrument to state-the-score-definition (consolidation): member of the new idea state-the-score-definition
