---
name: Asking agents not to read present source code did not hide it
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
The library source stayed in the workspace with only a prompt asking the agent not to read it first, and agents reached .orig backup files in 8% of runs.

## Sources
- notes/items/arxiv-org-abs-2605-15229.md: PBT-Bench agent view, section 3.1

## History
- 2026-11-16 b26: created from PBT-Bench
