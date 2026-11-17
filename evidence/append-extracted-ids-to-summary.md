---
name: Append regex-extracted paths and IDs to a model summary
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
At compaction, append the paths and IDs a regex extracts from the history to the model-written narrative summary. Untested for task completion.

## Sources
- notes/items/arxiv-org-abs-2610-31710.md: the note's hybrid proposal from the 79.1% against 16% retention gap

## History
- 2026-11-16 b59: created from Compact-Bench
