---
name: Score a second judgement only over items the first step found
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
When a task finds items and then judges them, such as detecting defects and rating severity, score the second judgement only over items correctly found in the first, so the two errors stay separate.

## Sources
- notes/items/arxiv-org-abs-2608-21298.md: classification F1 on the nocuous label, counted only over correctly detected smells

## History
- 2026-11-17 b84: created from the requirements inspection crossover experiment
