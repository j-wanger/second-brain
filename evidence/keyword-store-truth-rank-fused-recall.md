---
name: Keyword store as the source of truth, semantic index best effort, fused by rank
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
Write every memory to a full-text keyword store that is the source of truth and index it semantically only best effort; recall fuses the two ranked lists by reciprocal-rank fusion (k=60), robust to unreliable backend scores, and boosts pinned records.

## Sources
- sources/repos/sumanyumuku98__Nerveplane.md: src/core/memory.ts and src/memory/hybrid.ts (unmeasured)

## History
- 2026-11-18 b158: created from the Nerveplane repo study
