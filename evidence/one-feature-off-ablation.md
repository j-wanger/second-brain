---
name: Measure each feature by switching it off alone
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Build each component as an independent toggle and run an all-on baseline plus one run per component switched off, about 1/5 the cost of the full 2^5 matrix; interactions are not estimable.

## Sources
- sources/repos/cooperbench__CooperBench.md: scripts/run_team_ablation.py; unmeasured

## History
- 2026-11-17 b120: created from the CooperBench repo study
