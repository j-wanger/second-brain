---
name: Aggregate with the interquartile mean
aliases: [IQM, 25% trimmed mean]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Aggregate run-by-task scores with the interquartile mean, the mean of the middle 50%: less noisy than the mean and less wasteful than the median.

## Sources
- notes/items/arxiv-org-abs-2108-13264.md: rliable's aggregate_iqm; the note finds it adds little over a plain rate when scores are binary
- sources/repos/google-research__rliable.md: metrics.py aggregate_iqm trims 25% over the whole runs-by-tasks matrix (axis=None), not over per-task means

## History
- 2026-11-16 b15: created from Deep RL at the Edge of the Statistical Precipice
- 2026-11-17 b129: Sources line from the rliable repo study; statement unchanged
