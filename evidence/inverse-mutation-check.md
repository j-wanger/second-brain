---
name: Revert each part of a planted bug alone to prove it is needed
aliases: [inverse mutation testing]
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
For each file in a bug patch, revert only that file; at least one failing test must then pass. Otherwise that file is not needed and the bug is rejected.

## Sources
- notes/items/arxiv-org-abs-2512-18552.md: Self-Play SWE-RL, Sec. 2.3

## History
- 2026-11-16 b26: created from Self-Play SWE-RL
