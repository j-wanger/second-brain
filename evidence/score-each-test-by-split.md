---
name: Score each generated test by how it splits right and wrong solutions
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Give each test a sign, +1 if it passes every correct solution, else -1, and a magnitude: the fraction of wrong solutions it kills, or lets through if it is wrong. A correct test that kills nothing scores 0.

## Sources
- notes/items/arxiv-org-abs-2506-03136.md: CURE tester reward, Eq. 4, optimization/reward.py
- notes/items/gh-gen-verse-cure.md: repo optimization/reward.py; post_stage swaps means for all-or-nothing kills
- sources/repos/Gen-Verse__CURE.md: reward.py sign from passing all correct samples, magnitude from wrong-code kill means; needs no ground-truth code

## History
- 2026-11-16 b26: created from CURE
- 2026-11-16 b28: Sources line added, from the CURE repo
- 2026-11-17 b94: Sources line from the CURE repo note
