---
name: Transfer an evolved harness without its scores
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
When moving an evolved harness to a new task, export only the harness snapshot, drop the source run's scores and history, and start the target run from a fresh baseline.

## Sources
- notes/items/arxiv-org-abs-2611-03219.md: scripts/bootstrap_cross_dataset_mini_swe.py

## History
- 2026-11-16 b20: created from the continual harness-evolution paper
