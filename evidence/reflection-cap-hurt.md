---
name: Capping reflection length lowered test scores, even where it never bound
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence-}
---
Capping the reflection model at 2000 output tokens lowered average test score by 3.46 points against no merge across 4 tasks, including tasks where no output was truncated.

## Sources
- sources/repos/ChongZZZZ__GEPA_MERGE.md: paper draft, Qwen3-8B, seed 0 only; the repo's seed reruns show single cells moving up to 16 points, larger than this gap

## History
- 2026-11-17 b90: created from the GEPA merge repo
