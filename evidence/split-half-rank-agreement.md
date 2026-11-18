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
- 2026-11-18 b153: Sources line from the agentstats repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20372): a second study of one repository is not a second source (verifier precedent, f-b144); rerun_agreement in ranking.py is already cited, and the README warning is already its own finding bootstrap-rank-stability-biased; rohithreddybc__agentstats line removed; statement unchanged
