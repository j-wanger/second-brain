---
name: Report the shortfall below a target, with scores clipped at it
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Clip each score at a target gamma and report how far the mean falls short of gamma, so exceeding the target on easy tasks cannot offset failures elsewhere.

## Sources
- sources/repos/google-research__rliable.md: rliable metrics.py aggregate_optimality_gap; the README lists it beside probability of improvement; unmeasured

## History
- 2026-11-17 b129: created from the rliable repo study
