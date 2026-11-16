---
name: Show score distributions and the probability of improvement
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Beside any aggregate, plot the fraction of runs above each score threshold, and report P(X > Y) on a random task, computed per task as a Mann-Whitney U divided by n_x * n_y (ties 0.5), averaged across tasks.

## Sources
- notes/items/arxiv-org-abs-2108-13264.md: rliable's performance profiles and probability_of_improvement; assumes unpaired runs, and on 0/1 scores it is mostly ties

## History
- 2026-11-16 b15: created from Deep RL at the Edge of the Statistical Precipice
