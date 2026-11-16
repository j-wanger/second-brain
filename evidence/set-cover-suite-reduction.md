---
name: Reduce a suite by set cover over branches, mutants and real wrong samples
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Reduce a large test suite by greedy set cover over branches covered, mutants killed and real wrong samples caught, and check leave-one-model-out that the reduced suite still catches the held-out model's bugs.

## Sources
- notes/items/gh-evalplus-evalplus.md: tools/tsr/minimization.py; the project docs say the mini suite runs 23+ percent faster with almost the same effectiveness

## History
- 2026-11-16 b27: created from EvalPlus
