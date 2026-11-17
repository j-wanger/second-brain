---
name: Rank by a ratio against peers on the same solved tasks
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Divide a model's total on its solved tasks by the peer mean on the same tasks, counting a task only if at least 3 other models solved it, and give ranges from a 1,000-draw task bootstrap.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony's ranking across models with different solved sets; for paired runs on the same tasks the note prefers a plain paired difference
- sources/repos/La5u__Parsimony.md: SAME_TASK_MIN_MODELS = 3, leave-one-out peer mean and ratio of sums; the README ranks on solved tasks because task size and solved mix confound raw averages

## History
- 2026-11-16 b15: created from Parsimony
- 2026-11-17 b97: Sources line from the Parsimony repo study
