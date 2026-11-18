---
name: About 100 anchor items per scenario predicted full scores within 2%
kind: finding
attached_to:
  - {to: anchor-subset-predicts-full-eval, as: evidence+}
---
About 100 items per scenario, chosen from past models' per-item results, estimated full-benchmark scores with about 2 percent mean absolute error; most test models stayed under 4 percent.

## Sources
- notes/items/arxiv-org-abs-2402-14992.md: tinyBenchmarks section 5; learned from 30 to 395 past models per benchmark
- conflicts with: item-subsets-raise-variance
- notes/items/gh-felipemaiapolo-tinybenchmarks.md: README tables, mean absolute error 0.010 to 0.029 across scenarios at 100 items each; HELM Lite's three test models make its error not meaningful
- sources/repos/felipemaiapolo__tinyBenchmarks.md: README tables, 0.010 to 0.029 on leaderboard scenarios and 0.012 to 0.020 on AlpacaEval 2.0, no estimator best everywhere; each released subset is the best of five seeds on the test set

## History
- 2026-11-17 b78: created from tinyBenchmarks
- 2026-11-17 b80: Sources line from the tinyBenchmarks repo
- 2026-11-17 b125: Sources line added from the tinyBenchmarks repo study
