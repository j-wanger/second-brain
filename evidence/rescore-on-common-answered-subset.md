---
name: Rescore every model on the items all of them answered
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Beside a paired bootstrap that resamples the same items for every model, stratified by task, rescore all models on the items every one answered without failure, to show how much counting failures as wrong moves each model.

## Sources
- sources/repos/TianyuCodings__S1-Arena.md: scripts/bootstrap_compare.py; 95% intervals, rank intervals and pairwise win shares; unmeasured

## History
- 2026-11-17 b106: created from the S1-Arena repo study
