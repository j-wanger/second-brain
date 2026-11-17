---
name: Share one cluster bootstrap draw across every compared method
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Cluster tasks by repository and draw one matrix of cluster resamples per benchmark, shared by every method and executor, so differences between methods are paired resample by resample; a drawn repository carries all its runs.

## Sources
- sources/repos/TIGER-AI-Lab__StopLoss.md: stoploss/bootstrap.py; unmeasured

## History
- 2026-11-17 b106: created from the StopLoss repo
