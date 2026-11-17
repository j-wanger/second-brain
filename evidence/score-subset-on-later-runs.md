---
name: Score a benchmark subset on runs later than those that chose it
kind: technique
attached_to:
  - {to: subset-stratified-by-past-outcome, as: technique}
---
Let every combination of W earlier runs pick the subset and test on all later runs; per test run, score the signed gap between the subset's and the full set's resolve rate, summarised as RMSE and worst-case error.

## Sources
- sources/repos/SAILResearch__swe-agent-subset-selection.md: temporal_splits and run_errors in the replication package

## History
- 2026-11-17 b103: created from the subset-selection replication package
