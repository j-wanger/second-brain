---
name: Drop a cached query expansion whose sub-queries all came back empty
kind: technique
attached_to:
  - {to: keep-failed-outputs-out-of-the-cache, as: technique}
---
When every sub-query of a cached model query expansion returns nothing, drop that cache entry, since it is keyed by query and model and would replay the same misses on every warm repeat.

## Sources
- sources/repos/tobi__qmd.md: src/store.ts step 3c (unmeasured)

## History
- 2026-11-18 b160: created from the qmd repo study
- 2026-11-18 f-b160: verifier b160 (log 21286): re-attached from hybrid-retrieval to the new idea keep-failed-outputs-out-of-the-cache, which the b160 store_gap said no idea covered
