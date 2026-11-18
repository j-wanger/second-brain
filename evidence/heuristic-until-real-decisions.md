---
name: Run a hand-weighted heuristic until enough real decisions train the learned policy
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
An approval policy starts as a hand-weighted heuristic and hands over to an online classifier after 10 real developer decisions, calibrated after 20, with no synthetic labels; every trace records which scorer decided.

## Sources
- sources/repos/tanjalshukla__HedwigCLI.md: sc/ml_policy.py, sc/policy.py and SPEC.md (unmeasured)

## History
- 2026-11-18 b158: created from the HedwigCLI repo study
