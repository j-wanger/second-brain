---
name: Expose only the next tool on a contract path to the goal
kind: technique
attached_to:
  - {to: tool-exposure-timing, as: technique}
---
Give each tool a contract of state variables it requires and produces, search breadth-first from the current state to the goal state, and expose only the first tool on that path.

## Sources
- notes/items/arxiv-org-abs-2606-06284.md: find_minimal_causal_path and filter_cmtf; no test of wrong or missing contracts or of tasks with several valid paths
- sources/repos/R-Suresh__ToolChoiceConfusion.md: code/scaledExperiment.py filter_cmtf; tools skipped unless their requires set is already known

## History
- 2026-11-17 b84: created from the causal minimal tool filtering paper
- 2026-11-17 b103: Sources line from the ToolChoiceConfusion repo
