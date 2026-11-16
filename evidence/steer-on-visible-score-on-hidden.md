---
name: Steer a retry loop on visible tests; score on hidden ones only
aliases: [given tests vs hidden test]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Each loop step runs generated code against the task's visible example tests and moves on only when they fail; the hidden test is used for the score only, so the grader never steers the loop.

## Sources
- notes/items/arxiv-org-abs-2407-01502.md: the paper's baseline loops in code, with pass_at_k defaulting to 1

## History
- 2026-11-16 b9: created from AI Agents That Matter
