---
name: Run the reference solution through the harness first
aliases: [oracle agent, known-good run]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run the task's reference solution through the same harness in place of a model, to prove the task is solvable and the tests pass on a known-good answer before any agent is scored.

## Sources
- notes/items/gh-harbor-framework-harbor.md: Harbor's oracle agent runs solution/solve.sh instead of a model

## History
- 2026-11-16 b8: created from Harbor
