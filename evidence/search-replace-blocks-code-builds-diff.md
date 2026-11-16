---
name: Model writes search/replace blocks; code builds the diff
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
The model emits SEARCH/REPLACE blocks and a deterministic builder turns them into a unified diff with uniqueness checks and up to two retry rounds. Model-written unified diffs failed to apply in 7 of 9 development tries.

## Sources
- notes/items/arxiv-org-abs-2607-09691.md: the 7 of 9 count is from development tries, not a controlled comparison

## History
- 2026-11-16 b18: created from the act-context study
