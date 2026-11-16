---
name: Split by whole topic groups, not by item
aliases: [group-disjoint split]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Group tasks by their source (article, module, topic) and assign whole groups to test, then validation, then train, so no topic is shared across splits and learned text cannot carry an item's answer across them.

## Sources
- notes/items/arxiv-org-abs-2610-12601.md: tasks grouped by source article; overlap zero; test has 500 tasks over 254 topics

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper
