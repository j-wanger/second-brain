---
name: Grade a planted fault by the real bug's trigger tests
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Judge whether a generated fault stands in for a real one by comparing the tests it breaks with the real bug's trigger tests: same set (strong), a superset (strong plus additional), an overlap (partial), or overlap plus others.

## Sources
- sources/repos/da-123-snake__Mutantion-Generation-Study.md: coup.py; result data are not in the repo (unmeasured)

## History
- 2026-11-17 b121: created from the mutant-generation study repo
