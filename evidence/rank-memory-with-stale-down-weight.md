---
name: Rank memory by text match, tags, confidence, recency and use, down-weighting stale entries
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
Score memory recall as BM25 plus a tag bonus, times confidence, a recency decay with about a 100-day half-life and an access boost; multiply superseded entries by 0.3 and stale ones by 0.7, keeping them visible.

## Sources
- sources/repos/Bande-a-Bonnot__Boucle-framework.md: src/broca/search.rs; unmeasured

## History
- 2026-11-17 b89: created from the Boucle repo note
