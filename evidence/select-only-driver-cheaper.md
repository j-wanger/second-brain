---
name: A select-only model over code-built candidates beat a free tool-calling driver
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
An exploration driver where code enumerated candidate actions and a model only selected ran 17.5 s against 62.7 s and $0.001233 against $0.2530 per drive, proving 8, 9 and 8 actions against 3, 6 and 5.

## Sources
- sources/repos/reticlehq__reticle.md: bench/JEV-SCORECARD.md; one app, n=3 per arm, both arms hit the 24-step budget; the authors credit driver design, not model quality; first version mispriced

## History
- 2026-11-18 b152: created from the Reticle repo study
