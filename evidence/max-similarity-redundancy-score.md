---
name: Score a change's redundancy by its closest existing function
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
Embed every function a change adds and every function in the base snapshot, and score the change by the highest cosine similarity between them, after removing moved and renamed methods so a move is not counted as a copy.

## Sources
- notes/items/arxiv-org-abs-2601-21276.md: Max Redundancy Score with CodeSage-Large and PyRef; the max grows with PR size and has no threshold

## History
- 2026-11-17 b74: created from the agent PR redundancy study (2601.21276)
