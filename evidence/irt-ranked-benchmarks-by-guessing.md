---
name: An item response fit ranked a guessable benchmark last
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
Fitting an item response model to 12 models on 11 benchmarks ranked ARC-C last overall, with the highest mean guessing rate (about a quarter) and lowest difficulty, and Chinese SimpleQA first, with a guessing rate near 6%.

## Sources
- sources/repos/Joe-Hall-Lee__PSN-IRT.md: results/dataset_analysis_rankings.csv, total ranks 38 and 21 summed over six parameter ranks; 41,871 items from one evaluation suite; no repeats or variance given

## History
- 2026-11-17 b96: created from the PSN-IRT repo
