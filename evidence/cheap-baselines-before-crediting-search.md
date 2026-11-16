---
name: Compare a search against cheap non-search baselines
aliases: [textbook moves, one-shot redesign, seed at k]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Before crediting a search, score on fresh tasks: obvious hand fixes in every combination, one model call rewriting the seed, the seed rerun k times at matched cost, and the found agent minus each edit.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: harness/grid/, exp/oneshot_redesign*.py, exp/lineage_ablate.py; fresh set of 232 problems no loop saw

## History
- 2026-11-16 b6: created from the textbook-baselines study
