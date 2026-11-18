---
name: Test a surrogate-corrected estimate by degrading the surrogate with noise
kind: technique
attached_to:
  - {to: surrogate-scores-cut-eval-labels, as: technique}
---
To see how a surrogate-corrected estimate behaves as the cheap judge gets worse, mix the surrogate's scores with uniform noise at a weight gamma and rerun the estimator across gamma values.

## Sources
- sources/repos/zyecs__celeus.md: src/save/surrogate.py mixes gamma times the surrogate score with (1 - gamma) times uniform noise (unmeasured in the repo)

## History
- 2026-11-18 b165: created from the CELEUS repo study
