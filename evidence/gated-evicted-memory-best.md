---
name: Memory shown once after a failure, then removed, did best
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
A detailed memory record injected eagerly resolved 25.3%, gated on the first failed validation then pinned 24.9%, gated then evicted 27.6%; gating and eviction mainly stopped it doing harm.

## Sources
- notes/items/arxiv-org-abs-2610-27377.md: REM ablation; n=99, small differences; pinning lost to eviction in all three replicates

## History
- 2026-11-16 b59: created from REM
