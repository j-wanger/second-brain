---
name: Rerun only infra-looking empty results, and disclose it as best-of-N
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Rerun a benchmark task only when its empty result looks like infrastructure (fewer than 2 events, 3 or more API errors, an infra cut or a non-run), and disclose the result as best-of-N conditioned on infrastructure failure, not pass@1.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/swe_bench_pro/e1v2/auto_run.py and METHODOLOGY.md (unmeasured)

## History
- 2026-11-18 b151: created from the Ouroboros repo study
