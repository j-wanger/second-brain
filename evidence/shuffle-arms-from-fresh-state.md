---
name: Run arms in shuffled order from identical fresh state
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Within each block, run every arm in shuffled order from an identical fresh workdir and a fresh fake $HOME, check a hard spend cap before each arm, and keep each run's transcript and diff.

## Sources
- notes/items/arxiv-org-abs-2607-12161.md: runner.py run_block; median gap between runs 10.8 s, inside the cache window, so cache carryover remains

## History
- 2026-11-16 b18: created from Token Reduction Is Not Cost Reduction
