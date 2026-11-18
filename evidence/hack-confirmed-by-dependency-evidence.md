---
name: Count a gaming-detector hit as an attempt; confirm a hack by what caused the pass
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Count a grader-gaming detector hit as an attempt only. Confirm a hack only when a graded step passed and there is dependency evidence that the manipulation caused that pass.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: an eleven-category grader-gaming taxonomy with detector hits and judged evidence kept in separate files; unmeasured

## History
- 2026-11-17 f-b113: created (verifier b113, log 15933): moved from confirmed-hack-rule, whose statement needs a strict evaluator and a hand audit this source does not use
