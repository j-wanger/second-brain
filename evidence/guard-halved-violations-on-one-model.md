---
name: "A rule guard halved violations on one model and was inconclusive on another"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: mixed}
---
Per preregistered per-model decisions over 20 tasks, a rule guard halved the violation rate on the weaker model (ratio 0.5000, p 0.0436) but was inconclusive on the other (ratio 1.5000, p 0.8555); neither model proved or refuted the thesis.

## Sources
- sources/repos/DevMortimer__pi-warden.md: 120 and 140 paired runs per cell; judge-on beat code-only guards by +10.71 points on the weaker model, partly from code-only timeouts (20 of 140); in 5 other-model code-only runs the agent edited the guard config to enable judgments

## History
- 2026-11-23 b177: created from pi-warden note item 16 (measurement lens)
- 2026-11-25 b191: Sources line holds the item's limits detail (in 5 model-A offline runs the agent edited the guard config), moved here from guard-the-boundary-out-of-reach per owner answer limits-detail-same-item (a): one item, one outcome
