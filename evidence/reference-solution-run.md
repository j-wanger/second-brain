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
- notes/items/arxiv-org-abs-2610-36952.md: a reasoning-cost study ran each task's reference fix before generation and dropped tasks whose fix failed, timed out or already passed (328 of 501 BugsInPy bugs kept)

## History
- 2026-11-16 b8: created from Harbor
- 2026-11-16 b10: Sources line from the reasoning-cost study; statement unchanged
