---
name: Dropping any one feature group moved an outcome predictor's coverage by at most 1.3 points
kind: finding
attached_to:
  - {to: dual-head-outcome-halt, as: evidence+}
---
In an early-stop outcome predictor on SWE-bench Verified at threshold 0.95, removing any single feature group within a family moved coverage by at most 1.3 pp; the authors read the signal as redundantly encoded.

## Sources
- sources/repos/inphotoo__earlyeval.md: README ablation; 16 agents on one scaffold, leave-one-agent-out; only the bound is shown, not per-group numbers; data not committed

## History
- 2026-11-23 b179: created from earlyeval note item 10 (measurement lens)
