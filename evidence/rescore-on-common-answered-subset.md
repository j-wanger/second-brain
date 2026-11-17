---
name: Rescore every model on the items all of them answered
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Beside the full score, rescore all models on the items every one answered without failure, to show how much counting failures as wrong moves each model.

## Sources
- sources/repos/TianyuCodings__S1-Arena.md: scripts/bootstrap_compare.py, the common subset (a task left without items is dropped); unmeasured

## History
- 2026-11-17 b106: created from the S1-Arena repo study
- 2026-11-17 f-b106: moved from small-gaps-need-intervals to preregister-runs-keep-failures beside one-prompt-failure-scores-zero, and the paired bootstrap split off to stratified-bootstrap-over-runs (verifier b106, log 15195): the new part is a check on failure handling, not an interval
