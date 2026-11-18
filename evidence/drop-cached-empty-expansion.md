---
name: Drop a cached query expansion whose sub-queries all came back empty
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
When every sub-query of a cached model query expansion returns nothing, drop that cache entry, since it is keyed by query and model and would replay the same misses on every warm repeat.

## Sources
- sources/repos/tobi__qmd.md: src/store.ts step 3c (unmeasured)

## History
- 2026-11-18 b160: created from the qmd repo study
