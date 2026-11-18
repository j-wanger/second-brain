---
name: An embedding swap at a fixed cutoff traded recall types
kind: finding
attached_to:
  - {to: thresholds-need-provenance, as: evidence+}
---
Swapping embedding models at an inherited 0.55 similarity cutoff cut negative-query false positives from 0.7500 to 0.0000 and raised cross-language recall@5 to 1.0000, but chunk-boundary recall@5 fell from 0.5000 to 0.0000.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: multilingual-embedding-benchmark.md; 17 notes and 23 judged queries, directional, single machine

## History
- 2026-11-17 b116: created from the Basic Memory repo note
