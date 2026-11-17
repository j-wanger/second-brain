---
name: Seeds alone moved a coding agent's resolved rate by points
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Across five seeded runs per model, the standard error of the mean resolved rate was 0.3 to 1.8 points; three runs of one model scored 42.9, 39.0 and 44.8, a 5.8 point spread from seeds alone.

## Sources
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench, one minimal scaffold; each model runs five times and the leaderboard reports mean, standard error and pass@5; the three-run spread is from a fork's README
- sources/repos/SWE-rebench__SWE-bench-fork.md: README: the three runs, one model with mini-swe-agent 1.14.4 on 105 instances, mean 42.2, sample SD 3.0; an internal example run

## History
- 2026-11-16 b16: created from SWE-rebench
- 2026-11-17 b104: Sources line from the SWE-rebench harness fork repo study
