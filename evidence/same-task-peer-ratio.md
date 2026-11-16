---
name: Rank by a ratio against peers on the same solved tasks
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Divide a model's total on its solved tasks by the peer mean on the same tasks, counting a task only if at least 3 other models solved it, and give ranges from a 1,000-draw task bootstrap.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony's ranking across models with different solved sets; for paired runs on the same tasks the note prefers a plain paired difference

## History
- 2026-11-16 b15: created from Parsimony
