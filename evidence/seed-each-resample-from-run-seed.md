---
name: Derive each resampling iteration's seed from the run seed
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Give every bootstrap or permutation iteration the seed seed + offset, derived from the run seed, so results repeat across job counts and a ledger row replays exactly.

## Sources
- notes/items/gh-kaleidophon-deep-significance.md: deepsig seeds every bootstrap iteration this way under joblib parallelism; unmeasured
- notes/items/gh-google-research-rliable.md: the note infers rliable's resampling calls the global numpy RNG, bypassing random_state, so it says to seed every resample and record the seed (not run)
- notes/items/gh-metr-eval-analysis-public.md: METR seeds bootstrap iteration i with 42 + i, reproducible under joblib

## History
- 2026-11-16 b22: created from deep-significance
- 2026-11-17 b68: Sources line from the rliable repo
- 2026-11-17 b68: Sources line from METR eval-analysis-public
