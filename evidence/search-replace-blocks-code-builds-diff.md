---
name: Model writes search/replace blocks; code builds the diff
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
The model emits SEARCH/REPLACE blocks and a deterministic builder turns them into a unified diff with uniqueness checks and up to two retry rounds.

## Sources
- notes/items/arxiv-org-abs-2607-09691.md: the 7 of 9 count is from development tries, not a controlled comparison
- sources/repos/integrallis__act-context.md: a SEARCH matching more than once fails as ambiguous; trailing whitespace tolerated; per-edit failure reasons fed back

## History
- 2026-11-16 b18: created from the act-context study
- 2026-11-17 b132: Sources line added from the act-context repository note; the 7-of-9 diff-failure result moved to its own finding, model-unified-diffs-failed-to-apply (owner ruling 2026-11-17)
