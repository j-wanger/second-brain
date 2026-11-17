---
name: Measure capability as the human task length an agent finishes half the time
kind: technique
attached_to:
  - {to: success-decays-with-horizon, as: technique}
---
Rate tasks by skilled-human completion time, fit per agent a logistic of binary success on log2 human minutes, and invert it at a success rate such as 50%. The fit is unreliable at high success rates and with few points.

## Sources
- notes/items/arxiv-org-abs-2503-14499.md: METR time horizon paper, 170 tasks, over 800 human baselines; sklearn logistic with near-zero regularization; the fit's limits are the authors' own
- sources/repos/METR__eval-analysis-public.md: second study of METR's analysis code: logistic of success on log2 human time, horizon read where the fit crosses the threshold

## History
- 2026-11-17 b79: created from the METR time horizon paper; no technique held the horizon fit itself
- 2026-11-17 b98: Sources line from a second METR eval-analysis-public study
