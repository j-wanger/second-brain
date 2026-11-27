---
name: "Fit a human task-length horizon at a stated success rate"
kind: technique
attached_to:
  - {to: success-decays-with-horizon, as: technique}
---
Optionally fit per agent a logistic of success on log2 skilled-human minutes, read at a stated success rate. It gives a human task length, not agent elapsed time or evidence at another reliability; sparse or extrapolated fits are weak.

## Sources
- notes/items/arxiv-org-abs-2503-14499.md: METR time horizon paper, 170 tasks, over 800 human baselines; sklearn logistic with near-zero regularization; the fit's limits are the authors' own
- sources/repos/METR__eval-analysis-public.md: second study of METR's analysis code: logistic of success on log2 human time, horizon read where the fit crosses the threshold

## History
- 2026-11-17 b79: created from the METR time horizon paper; no technique held the horizon fit itself
- 2026-11-17 b98: Sources line from a second METR eval-analysis-public study
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/2 (sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md; review/evaluation-2-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
