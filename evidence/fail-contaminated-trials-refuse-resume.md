---
name: Fail contaminated control trials and refuse to resume
kind: technique
attached_to:
  - {to: verify-arm-isolation, as: technique}
---
In the no-aid arm, scan every trajectory for the aid's markers, such as its loaded-content header or install path; mark any hit trial failed, write a report, and refuse to resume a run already holding contamination.

## Sources
- sources/repos/benchflow-ai__skillsbench.md: experiments/scripts/run_opencode_daytona_ablation.py, CONTAMINATION_MARKERS (unmeasured)

## History
- 2026-11-17 b116: created from the SkillsBench repo note
- 2026-11-19 b169: moved from check-the-scoring-instrument to verify-arm-isolation (consolidation): member of the new idea verify-arm-isolation
