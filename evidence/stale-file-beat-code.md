---
name: Agents followed a stale instruction file over the code
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
  - {to: state-precedence-between-instruction-files, as: evidence+}
---
With no stated precedence, 90.1% of coding agents' convention choices followed a stale instruction file and 4.2% followed the existing code it contradicted.

## Sources
- notes/items/arxiv-org-abs-2610-30571.md: 40 synthetic projects, 2 runs per cell, two agents; clean, consistent conflicts

## History
- 2026-11-16 b52: created from the stale instruction files paper
