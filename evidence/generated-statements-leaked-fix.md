---
name: Task statements written from the fix leaked it
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
Task statements a model generated from merged PRs leaked some implementation detail in 23% of cases and the solution in 2.4%, per a model judge.

## Sources
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 sec 3.6

## History
- 2026-11-16 b17: created from SWE-rebench V2
