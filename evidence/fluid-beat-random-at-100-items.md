---
name: Adaptive IRT scoring still beat random items at 100 items
kind: finding
attached_to:
  - {to: adaptive-eval-gain-is-early, as: evidence-}
---
At 100 items, ability scoring with adaptive selection beat random sampling: rank distance 8.7 vs 16.9, total variation across checkpoints 6.1 vs 19.8, saturation correlation 0.85 vs 0.64.

## Sources
- notes/items/arxiv-org-abs-2509-11106.md: Fluid Benchmarking, Tables 1-2; English pretraining checkpoints only

## History
- 2026-11-17 b79: created from Fluid Benchmarking; the gap at 100 items limits the claim that random selection catches up within tens of items
