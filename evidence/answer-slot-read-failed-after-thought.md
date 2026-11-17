---
name: Reading a fixed answer slot after a thought found almost no answer mass
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
For one diffusion model after a thought, reading a fixed answer slot left median label mass 0.002 on 93 pilot questions; reading the first token after the closed thought gave 1.000. Without a thought both reads agreed (0.806 against 0.817).

## Sources
- sources/repos/TianyuCodings__S1-Arena.md: thinking_lm.py notes; one model, pilot questions only, no trial count

## History
- 2026-11-17 b106: created from the S1-Arena repo study
