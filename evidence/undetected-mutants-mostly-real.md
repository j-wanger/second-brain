---
name: Most mutants a large oracle suite missed were real bugs
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence-}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Of 65 mutants no test in a 35-80x larger oracle suite caught, one rater found 49 real bugs the oracle missed, 9 equivalent and 7 from an ambiguous spec.

## Sources
- notes/items/arxiv-org-abs-2609-35841.md: Table 5, one rater; 3 of the 9 equivalent only break on inputs the spec forbids

## History
- 2026-11-16 b27: created from the test-aware mutant generation paper
