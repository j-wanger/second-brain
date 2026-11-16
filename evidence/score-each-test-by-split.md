---
name: Score each generated test by how it splits right and wrong solutions
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Give each test a sign, +1 if it passes every correct solution, else -1, and a magnitude: the fraction of wrong solutions it kills, or lets through if it is wrong. A correct test that kills nothing scores 0.

## Sources
- notes/items/arxiv-org-abs-2506-03136.md: CURE tester reward, Eq. 4, optimization/reward.py

## History
- 2026-11-16 b26: created from CURE
