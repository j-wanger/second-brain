---
name: "A rule guard halved violations on one model and was inconclusive on another"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: mixed}
---
Per preregistered per-model decisions over 20 tasks, a rule guard halved the violation rate on the weaker model (ratio 0.5000, p 0.0436) but was inconclusive on the other (ratio 1.5000, p 0.8555); neither model proved or refuted the thesis.

## Sources
- sources/repos/DevMortimer__pi-warden.md: 120 and 140 paired runs per cell; judge-on beat code-only guards by +10.71 points on the weaker model, partly from code-only timeouts (20 of 140)

## History
- 2026-11-23 b177: created from pi-warden note item 16 (measurement lens)
