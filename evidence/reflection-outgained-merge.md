---
name: Reflection gained far more per step than merge
kind: finding
attached_to:
  - {to: merge-variants-by-behaviour, as: evidence-}
---
Per step, reflection gained about 10x more than merge on one model; on the other, merge was slightly negative on average.

## Sources
- notes/items/arxiv-org-abs-2610-34027.md: section 5; Qwen3-8B and gpt-4.1-mini
- sources/repos/ChongZZZZ__GEPA_MERGE.md: paper draft, Qwen3-8B seed 0: mean gain +0.022 per reflect step vs +0.002 per merge, 6.85x per metric call; the draft later contradicts its descendants reading

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic
- 2026-11-17 b90: Sources line from the GEPA merge repo
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; it compares reflection with merge steps, not search with and without an archive; it limits the value of the merge technique); attached to merge-variants-by-behaviour as evidence-
