---
name: Keep grader logs under a run-wide budget and flag every cut
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Clip each grading invocation's log to head and tail with a cut count; past the evaluation-wide budget, keep only the last 2000 characters. Flag every capped log truncated, so a cut log is never mistaken for the whole.

## Sources
- sources/repos/facebookresearch__swe-sweep.md: eval/suites/utils/evaluation.py, OVER_BUDGET_TAIL (unmeasured)

## History
- 2026-11-17 b125: created from the SWE-sweep repo study
