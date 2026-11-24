---
name: Audit tasks whose observed difficulty departs from predicted difficulty
kind: technique
attached_to:
  - {to: task-instruction-matches-hidden-tests, as: technique}
  - {to: benchmark-contamination, as: technique}
---
After rollouts, compare each task's observed difficulty with its predicted difficulty and audit the outliers: unexpectedly hard tasks for infeasibility or evaluator mismatch, unexpectedly easy ones for contamination.

## Sources
- sources/web/arxiv-2608-05797.md: Predicting Task Difficulty Without Rollouts; the residual check runs after rollouts, not before; it cites OpenAI's SWE-bench Verified audit of frequently failed tasks (held in narrow-and-wide-tests) as the case of broken hard tasks

## History
- 2026-11-24 b184: created; technique on task-instruction-matches-hidden-tests (finding broken tasks) and benchmark-contamination (finding memorised ones); check-difficulty-labels-against-outcomes is about author labels, so not attached there
