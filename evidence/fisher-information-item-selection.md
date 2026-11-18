---
name: Pick the next item by Fisher information under a per-benchmark 2PL model
kind: technique
attached_to:
  - {to: adaptive-eval-gain-is-early, as: technique}
---
Fit a 2PL item-response model per benchmark, estimate ability by MAP, and give next the unused item with the most Fisher information, a^2 p(1-p), at the current ability. One model over all benchmarks, or 2-5 dimensions, did worse.

## Sources
- notes/items/arxiv-org-abs-2509-11106.md: Fluid Benchmarking, item model fit on 102 leaderboard models; it must be refit as models improve, and the released code replays precomputed responses offline
- notes/items/gh-allenai-fluid-benchmarking.md: engine.py picks the unused item with highest a^2 P (1-P) at the current ability, re-estimates by MAP or MLE (Newton-Raphson with bisection fallback), and repeats to n_max; py-irt variational fit with fixed seeds
- sources/repos/allenai__fluid-benchmarking.md: engine.py picks the unused item with most Fisher information, updates ability after each answer, ignores unadministered items, scores by ability not accuracy; the dimension comparison is not in this note

## History
- 2026-11-17 b79: created from Fluid Benchmarking
- 2026-11-17 b79: Sources line from the fluid-benchmarking repo
- 2026-11-17 b112: Sources line from the fluid-benchmarking repo study
