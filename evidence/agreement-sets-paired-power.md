---
name: Model agreement decides the power of a paired accuracy test
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: mixed}
---
In simulation, a 0.02 accuracy gain at baseline 0.7 on 1000 items had power from 0.119 (Type-M 3.004) at minimal agreement to 1.000 at maximal; at agreement 0.975, baseline 0.8, 500 items, power was 0.800.

## Sources
- sources/repos/dallascard__NLP-power-analysis.md: accuracy.ipynb; hypothesized parameters, 10000 draws, alpha 0.05, not measured on real models

## History
- 2026-11-17 b121: created from the NLP power-analysis repo
- 2026-11-17 f-b121: also attached evidence- to small-gaps-need-intervals (verifier b121, log 16892): at high agreement a 2-point gap on 500 items was detected 80% of the time
- 2026-11-18 x: attached both for and against small-gaps-need-intervals; now one mixed attachment (owner ruling: mixed type)
