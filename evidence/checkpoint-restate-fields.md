---
name: A mid-conversation checkpoint makes the model restate the brief in fixed fields
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At set turns, inject a checkpoint that makes the model output, before revising further, the original objective, hard constraints, current design choice, what is essential versus optional, two alternatives, and the biggest risks of over-complexity and drift.

## Sources
- sources/repos/kruthof__driftbench.md: prompts/checkpoint.j2; its measured effect is checkpoint-reelicitation-split-by-model

## History
- 2026-11-18 b136: created from the DriftBench repo study
