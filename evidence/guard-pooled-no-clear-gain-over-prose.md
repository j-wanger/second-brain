---
name: "Pooled over two models, a rule guard showed no clear gain over prose rules"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
In a preregistered A/B of 780 runs on two models, pooled after the run, a guard against prose rules alone had violation runs 16 vs 24 (ratio 0.6667, p 0.1215), success +1.15 points (-0.77 to +3.08) and token ratio 1.22.

## Sources
- sources/repos/DevMortimer__pi-warden.md: pooling is post hoc and decides nothing; the registered decision is per model; control cells already passed 88% to 92%

## History
- 2026-11-23 b177: created from pi-warden note item 15 (measurement lens)
