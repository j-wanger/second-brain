---
name: Where a policy sat in context decided whether compaction erased it
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
The same policy decayed +0 in a preserved system message, but +50 given as a user instruction, +45 as a memory entry and +33 as tool output.

## Sources
- notes/items/arxiv-org-abs-2606-22528.md: Sec. 3 channel test; one author

## History
- 2026-11-16 b65: created from the governance-decay (compaction) paper
