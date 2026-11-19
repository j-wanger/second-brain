---
name: Measure saturation as top-1 versus top-5 gap over its noise
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
  - {to: plan-benchmark-retirement, as: technique}
---
Take the gap between a leaderboard's top-1 and top-5 scores, divide by the gap's standard error, map it to an index exp(-R^2), and bin it; a high index means the benchmark can no longer tell its best models apart.

## Sources
- notes/items/arxiv-org-abs-2602-16763.md: Section 2; n_eff = sqrt(n) is a deliberate fudge, and the formula assumes independent binomial scores; under changed k and alpha ranks held (Spearman 0.88-0.92) but only 18-48% of benchmarks kept their bin, so use ranks, not bins
- sources/repos/evaleval__benchmark-saturation.md: saturation_utils.py computes exp(-R_norm^2) with n_eff = test_size^0.5, while the README states S_index = 1 - (R_norm / SE_delta)

## History
- 2026-11-17 b76: created from the benchmark saturation study
- 2026-11-17 f-b76: Sources line gets the bin instability (verifier b76, log 11721), from the dropped saturation-bins-unstable
- 2026-11-17 b124: Sources line from the benchmark-saturation repo study
- 2026-11-19 b168: attached to plan-benchmark-retirement as technique (promotion pass): a retirement trigger as well as a signal-to-noise measure
