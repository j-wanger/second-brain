---
name: Start an adaptive test at the population's mean ability
kind: technique
attached_to:
  - {to: adaptive-eval-gain-is-early, as: technique}
---
Start an adaptive test's ability estimate at a population prior: the mean fitted ability of the leaderboard models already scored on that benchmark.

## Sources
- sources/repos/allenai__fluid-benchmarking.md: scripts/run_experiments.py, mean over Open LLM Leaderboard models

## History
- 2026-11-17 b112: created from the fluid-benchmarking repo study
