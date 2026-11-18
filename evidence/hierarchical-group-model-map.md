---
name: Pick a model per task group, shrunk to the global mean
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Route each task to the best model for its group at the finest grouping with at least 50 samples, with group scores shrunk toward the model's global mean (weight 500), falling back to coarser groups and then a global default.

## Sources
- sources/repos/alphaXiv__agent-as-a-router-c4474ce1.md: id_repro.py

## History
- 2026-11-17 b112: created from the agent-as-a-router repo study
