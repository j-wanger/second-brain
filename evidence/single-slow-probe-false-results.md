---
name: One slow liveness probe on a loaded runner gave false results
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
One slow liveness probe on a loaded Windows runner caused false results, so the harness counts its bridge down only after three probe misses in a row and marks such windows inconclusive, asking for a re-run.

## Sources
- notes/items/gh-reticlehq-reticle.md: apps/e2e/harness-rules.md rule 4 and gate-harness.mjs; the observation is stated, not counted

## History
- 2026-11-16 b47: created from the Reticle study
