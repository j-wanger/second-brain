---
name: Derive each resampling iteration's seed from the run seed
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Give every bootstrap or permutation iteration the seed seed + offset, derived from the run seed, so results repeat across job counts and a ledger row replays exactly.

## Sources
- notes/items/gh-kaleidophon-deep-significance.md: deepsig seeds every bootstrap iteration this way under joblib parallelism; unmeasured

## History
- 2026-11-16 b22: created from deep-significance
