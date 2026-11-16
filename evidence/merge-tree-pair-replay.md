---
name: Count pairwise merge conflicts with git merge-tree
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Measure conflicts between two branches deterministically by running git merge-tree --write-tree on their heads: exit 0 is clean, exit 1 a conflict; parse the conflicted paths and CONFLICT type lines.

## Sources
- notes/items/arxiv-org-abs-2607-04697.md: run_replay.py in the replication repo; also run on every past merge's two parents as a before-and-after measure

## History
- 2026-11-16 b33: created from the agent pull-request conflict study
