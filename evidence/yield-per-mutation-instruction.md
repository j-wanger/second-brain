---
name: Score each mutation instruction by how often it improves its child
kind: technique
attached_to:
  - {to: search-memory-as-tested-factors, as: technique}
---
Log which mutation instruction produced each candidate and score it by how often its child beats the parent, so instructions that do not earn their place can be dropped.

## Sources
- notes/items/arxiv-org-abs-2309-16797.md: Promptbreeder Table 7

## History
- 2026-11-16 b29: created from Promptbreeder
