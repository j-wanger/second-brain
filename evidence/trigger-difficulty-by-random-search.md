---
name: Label each planted bug by how hard random inputs reach its trigger
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Record each planted bug's trigger condition and give it a difficulty level by how hard random search hits that trigger in 200 examples: one constraint, several at once, or cross-function and stateful.

## Sources
- notes/items/arxiv-org-abs-2605-15229.md: PBT-Bench problem.yaml trigger_condition and sas_data, section 3.2

## History
- 2026-11-16 b26: created from PBT-Bench
