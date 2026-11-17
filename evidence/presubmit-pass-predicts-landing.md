---
name: Tests passing before submit predicted landing
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
In a merge queue's landing predictor, tests passing before submit were among the strongest predictors that a change would land.

## Sources
- notes/items/doi-org-10-1145-3302424-3303970.md: Section 7.2; transfer elsewhere inferred

## History
- 2026-11-16 b44: created from the SubmitQueue paper (Keeping Master Green at Scale); a cheap deterministic signal predicts the costly outcome
