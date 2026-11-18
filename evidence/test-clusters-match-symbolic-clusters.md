---
name: Test-based program clusters matched symbolic-execution clusters
kind: finding
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: evidence+}
---
Clustering sampled programs by their outputs on generated tests agreed with clustering by symbolic execution at Rand index 0.947 on MBPP.

## Sources
- notes/items/gh-msv-lab-specfix.md: the SpecFix artifact's side study README; number not rerun
- sources/repos/msv-lab__SpecFix.md: experiment/crosshair_cluster_comparison README output 0.9470435347628331; MBPP only, CrossHair 30 s per pair, sample size and model not stated

## History
- 2026-11-16 b46: created from the SpecFix repo
- 2026-11-18 b143: Sources line from the SpecFix repo study
