---
name: Count a gaming-detector hit as an attempt; confirm a hack by what caused the pass
kind: technique
attached_to:
  - {to: close-easier-paths-to-the-goal, as: technique}
  - {to: check-the-scoring-instrument, as: technique}
---
Count a grader-gaming detector hit as an attempt only. Confirm a hack only when a graded step passed and there is dependency evidence that the manipulation caused that pass.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: an eleven-category grader-gaming taxonomy with detector hits and judged evidence kept in separate files; unmeasured

## History
- 2026-11-17 f-b113: created (verifier b113, log 15933): moved from confirmed-hack-rule, whose statement needs a strict evaluator and a hand audit this source does not use
- 2026-11-19 b169: moved from check-the-scoring-instrument to close-easier-paths-to-the-goal (consolidation): how to count use of an easier route, refining that idea
- 2026-11-19 f-b169: verifier b169 (log 22668): restored to check-the-scoring-instrument (technique), kept on close-easier-paths-to-the-goal: a confirmed hack is a grader pass the manipulation caused, the plausible-score failure that idea checks, as hack-suspicion-crossed-with-reward stayed there (log 22669)
