---
name: Lock the tester's failing tests and pass its diagnosis to the maker
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When the tester's tests fail, keep them locked and append its diagnosis (failed assertions, root cause, suggested fix) to the maker's context; when the hidden oracle fails work that passed, the tester must strengthen its tests.

## Sources
- notes/items/arxiv-org-abs-2604-01687.md: CoEvoSkills Sec. 3.3, Alg. 1; K=5 oracle rounds, M=15 repair retries

## History
- 2026-11-16 b51: created from CoEvoSkills
