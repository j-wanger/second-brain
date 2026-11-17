---
name: Revisable self-tests beat frozen self-tests
kind: finding
attached_to:
  - {to: revise-self-tests-or-code, as: evidence+}
---
Across three models, an agent revising its own tests and code scored 78.2 / 90.8 / 59.3; with its tests frozen, 70.1 / 79.6 / 57.4, below test-free reflection (72.1 / 81.5 / 54.1) on two.

## Sources
- notes/items/arxiv-org-abs-2608-16742.md: table 4, RepoEval, 455 tasks; no variance or significance reported

## History
- 2026-11-16 b52: created from TDD-Agent
