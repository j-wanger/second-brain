---
name: Check ranking stability on two disjoint halves of the runs
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Split each cell's runs into two disjoint halves, rank systems on each half, and compare the rankings: Kendall tau, the chance the top system is the same, and a flip matrix.

## Sources
- notes/items/gh-rohithreddybc-agentstats.md: agentstats' rerun_agreement in ranking.py

## History
- 2026-11-16 b23: created from agentstats
