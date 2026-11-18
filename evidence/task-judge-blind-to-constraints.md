---
name: Judge task completion without showing the constraints
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Score whether each response addresses the task with a separate judge that never sees the constraints, so a response cannot score by obeying the constraints while ignoring the task.

## Sources
- sources/repos/deep-spin__SEQUOR.md: multi_if README task evaluation (unmeasured)

## History
- 2026-11-17 b121: created from the SEQUOR repo study
- 2026-11-17 f-b121: verifier b121 (log 16924): moved from score-each-demand to obligations-before-prohibitions; scoring the task as headline keeps a response that obeys the constraints but ignores the task from passing
