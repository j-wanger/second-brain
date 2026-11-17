---
name: Distil a lesson at each subtask end, stripped of repo detail
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
At the end of each subtask, an extractor using the agent's model judges success, then distils a success pattern or a failure-avoidance rule, stripping repo-specific detail such as file paths.

## Sources
- notes/items/arxiv-org-abs-2602-21611.md: Section 3.5; the extractor grades its own success

## History
- 2026-11-16 b58: created from the subtask-level memory paper (arXiv 2602.21611)
