---
name: Showing the tests raised mutants that pass base tests and fail the oracle, not their subtlety
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
Test-aware prompting gave 87.8% (HumanEval) and 79.1% (MBPP) mutants that passed the base tests and failed the oracle, against 12.2% and 23.0% test-blind and 4.4% and 5.7% for mutmut; median oracle kill rates stayed about 10-30% either way.

## Sources
- notes/items/arxiv-org-abs-2609-35841.md: Table 4 and Fig. 5; one highlighted model, single-function Python puzzles

## History
- 2026-11-16 b27: created from the test-aware mutant generation paper
- 2026-11-16 f-b27: statement corrected (verifier b27, log 3423): the rates are SUCCESS mutants (pass the base tests, fail the oracle), not all valid survivors, which would also count UNDETECTED
