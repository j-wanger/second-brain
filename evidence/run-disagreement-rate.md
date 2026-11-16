---
name: Measure how often two runs of one cell disagree
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
For each system-task cell with k successes in R runs, the unbiased chance two runs differ is 2k(R-k)/(R(R-1)). Its mean over cells, D, splits score variation into run noise and real system-by-task differences.

## Sources
- notes/items/gh-rohithreddybc-agentstats.md: agentstats' run_disagreement and rho_run; library code, not a study

## History
- 2026-11-16 b23: created from agentstats
