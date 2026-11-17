---
name: Tests built to kill token mutants missed about 23% of intent faults
kind: finding
attached_to:
  - {to: behaviour-coverage-against-intent, as: evidence+}
---
Subsuming mutation score was 0.817 for intent mutants and 0.77 for token mutants; tests built to kill token mutants missed about 23% of the combined fault set. Alternative implementations of the unchanged intent were weakest (0.66, 7.2% subsuming contribution).

## Sources
- notes/items/arxiv-org-abs-2607-05149.md: Section V; the abstract's 55% figure and one Table V count do not reconcile with the body; HumanEval+ tests assumed complete

## History
- 2026-11-17 b79: created from the intent-based mutation testing paper
