---
name: Model writes search/replace blocks; code builds the diff
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
The model emits SEARCH/REPLACE blocks and a deterministic builder turns them into a unified diff with uniqueness checks and up to two retry rounds.

## Sources
- notes/items/arxiv-org-abs-2607-09691.md: act-context patch construction; why the builder replaced model-written diffs is the finding model-unified-diffs-failed-to-apply

## History
- 2026-11-16 b18: created from the act-context study
- 2026-11-17 b132: Sources line added from the act-context repository note; the 7-of-9 diff-failure result moved to its own finding, model-unified-diffs-failed-to-apply (owner ruling 2026-11-17)
- 2026-11-18 f-b132: integrallis__act-context line removed (verifier b132, log 18264): the split is right; the added Sources line counts the same technique of the same work twice
- 2026-11-18 f-b132: paper Sources line no longer carries the 7-of-9 count, which lives on model-unified-diffs-failed-to-apply (verifier b132, log 18266; owner ruling 2026-11-17)
