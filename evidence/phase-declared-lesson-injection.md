---
name: The agent declares its phase; lessons for that phase are injected
kind: technique
attached_to:
  - {to: retrieve-by-current-step, as: technique}
---
At each phase change the agent names its phase (Analyze, Reproduce, Edit, Verify) and a short objective; memory is filtered to that phase and the top-1 lesson by description similarity is injected at the subtask start.

## Sources
- notes/items/arxiv-org-abs-2602-21611.md: Sections 3.2-3.4; the paper calls a wrong top-1 "fatal noise"

## History
- 2026-11-16 b58: created from the subtask-level memory paper (arXiv 2602.21611)
