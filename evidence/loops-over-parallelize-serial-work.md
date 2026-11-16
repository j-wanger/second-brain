---
name: Agent loops split serial requirements into parallel work
kind: finding
attached_to:
  - {to: single-writer-agents, as: evidence+}
---
Closed-source agent loops over-parallelized (width ratio 1.08 to 1.14), mostly by splitting requirements that depended on each other.

## Sources
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench; dependency edges come only from hunk overlap or symbol dependence, with hot monoliths, generated artifacts and lockfiles dropped since a file most changes touch adds no signal; non-causal, models mixed

## History
- 2026-11-16 b13: created from LoopsBench
