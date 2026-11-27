---
name: "Investigate aid markers in no-aid trials before using their results"
kind: technique
attached_to:
  - {to: verify-arm-isolation, as: technique}
---
In the no-aid arm, scan trajectories for the aid's markers, such as its loaded-content header or install path. Investigate a hit as possible exposure; clear a harmless one, and rerun, exclude transparently or narrow only an affected claim, original kept.

## Sources
- sources/repos/benchflow-ai__skillsbench.md: experiments/scripts/run_opencode_daytona_ablation.py, CONTAMINATION_MARKERS (unmeasured)

## History
- 2026-11-17 b116: created from the SkillsBench repo note
- 2026-11-19 b169: moved from check-the-scoring-instrument to verify-arm-isolation (consolidation): member of the new idea verify-arm-isolation
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
