---
name: Agent pull-request conflict rate rose with change size, then flattened
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
In simulated merges of unmerged agent pull requests, the conflict rate was about 9.9% at a median of 2 changed lines, about 30% at 25 lines, and a plateau of 32-33% at 46-185 lines.

## Sources
- notes/items/arxiv-org-abs-2604-03551.md: AgenticFlict, section 4; it dips slightly for the largest decile; same stale-sample bias and no age control

## History
- 2026-11-17 b83: created from AgenticFlict
