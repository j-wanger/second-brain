---
name: Reduce a suite by set cover over branches, mutants and real wrong samples
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Reduce a large test suite by greedy set cover over branches covered, mutants killed and real wrong samples caught, and check leave-one-model-out that the reduced suite still catches the held-out model's bugs.

## Sources
- notes/items/gh-evalplus-evalplus.md: tools/tsr/minimization.py; the project docs say the mini suite runs 23+ percent faster with almost the same effectiveness
- notes/items/doi-org-10-1145-2635868-2635921.md: the size of a greedy kill-preserving subset over the full suite size as a deterministic redundancy score (proposed, untried); greedy matched an optimizer within 5.26pp

- notes/items/arxiv-org-abs-2308-16557.md: MuTAP keeps the assertion killing the most mutants, then the next, until no further gain
- sources/repos/ExpertiseModel__MuTAP.md: greedy_test_generator.py runs each assertion on every mutant and keeps only those failing at least once, sorted by failure count
- sources/repos/evalplus__evalplus.md: repo study, tools/tsr/minimization.py greedy min set cover

## History
- 2026-11-16 b27: created from EvalPlus
- 2026-11-16 b35: Sources line added from the test-suite reduction trade-offs paper
- 2026-11-16 b54: gained a Sources line from MuTAP
- 2026-11-17 b93: Sources line added from the MuTAP repo study
- 2026-11-17 b124: Sources line from the EvalPlus repo study
