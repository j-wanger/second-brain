---
name: Check ranking stability on two disjoint halves of the runs
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Split each cell's runs into two disjoint halves, rank systems on each half, and compare the rankings: Kendall tau, the chance the top system is the same, and a flip matrix.

## Sources
- notes/items/gh-rohithreddybc-agentstats.md: agentstats' rerun_agreement in ranking.py
- sources/repos/rohithreddybc__agentstats.md: rerun agreement from two disjoint run sets per cell; the README warns that bootstrap-versus-full-data rank stability is no measure of rerun agreement

## History
- 2026-11-16 b23: created from agentstats
- 2026-11-18 b153: Sources line from the agentstats repo study; statement unchanged
