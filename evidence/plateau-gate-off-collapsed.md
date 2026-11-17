---
name: Removing the merge plateau gate let merges stack and collapsed one task
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
Turning off a prompt optimizer's merge plateau gate let 7 merges through instead of 1; the stacked overlong prompt broke the model's JSON output and one task's test score fell from 43.0 to 1.67.

## Sources
- sources/repos/ChongZZZZ__GEPA_MERGE.md: adaptive_merge.py comments and paper draft; Qwen3-8B, seed 0, 4 tasks, 3 of which dropped

## History
- 2026-11-17 b90: created from the GEPA merge repo
