---
name: Accept a skill rewrite only past a margin on median-of-3 scores
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Accept a rewritten skill only if its mean over selection tasks, each the median of 3 judged rollouts, beats the current best by more than 0.05; the rollouts share a cached prompt, so cost is about 1.3x, not 3x.

## Sources
- sources/repos/garrytan__gbrain.md: src/core/skillopt/validate-gate.ts

## History
- 2026-11-17 b126: created from the gbrain repo study
