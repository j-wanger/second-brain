---
name: Phase prompting alone gave a small part of the step-memory gain
kind: finding
attached_to:
  - {to: retrieve-by-current-step, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
On Claude 3.7, structured phase prompting alone gave +1.0, removing the category filter gave +1.6, raw trajectories instead of abstracted lessons +1.2, and the full step-keyed memory +3.9.

## Sources
- notes/items/arxiv-org-abs-2602-21611.md: ablations look like single runs; no variance reported

## History
- 2026-11-16 b58: created from the subtask-level memory paper (arXiv 2602.21611)
