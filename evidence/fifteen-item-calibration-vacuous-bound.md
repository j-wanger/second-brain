---
name: "A 15-item calibration gave a vacuous error bound"
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A split-conformal bound on a constraint classifier's false-negative rate, calibrated on 15 items, was 1.000 at confidence 0.95, so it said nothing; before calibration the classifier missed 0.6333 of constraints in that set.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: results/conformal_residual_risk.json; 200 items with 30 constraints split 15/15

## History
- 2026-11-18 b154: created from the knowledge-triage repo study
