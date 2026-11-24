---
name: "Early guard batches cut violations on one model and changed nothing on a clean one"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: mixed}
---
In early rules-only batches, runs with a rule violation were 7 of 50 without a guard vs 1 of 50 with it on one model, and 0/25 vs 0/25 on a model that broke no rules.

## Sources
- sources/repos/DevMortimer__pi-warden.md: first fixture and an earlier checker, not comparable with later rows task by task; 5 tasks x 5 repeats per batch

## History
- 2026-11-23 b177: created from pi-warden note item 21 (measurement lens)
