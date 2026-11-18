---
name: Report a judge panel's spread, not only its mean
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Have three judge models each answer yes, partial or no against hidden ground truth. Report the strict score (yes only) and lenient score (partial as 0.5) beside consensus, any-judge and full-agreement rates.

## Sources
- sources/repos/malusamayo__CRBugBench.md: tests/judge_runtime.py and judge_common.py; panel of three models from different vendors, set per task

## History
- 2026-11-18 b139: created from the CRBugBench repo study
