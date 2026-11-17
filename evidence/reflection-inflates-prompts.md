---
name: Reflective prompt search almost always lengthened the prompt
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
In one prompt optimizer, 99% of reflective mutations made the prompt longer, median +1,750 characters per step; across a run prompts grew 25-30x from the seed, and 170x on an instruction-following benchmark.

## Sources
- sources/repos/ChongZZZZ__GEPA_MERGE.md: paper draft, Qwen3-8B, 661 reflect candidates, seed 0

## History
- 2026-11-17 b90: created from the GEPA merge repo
