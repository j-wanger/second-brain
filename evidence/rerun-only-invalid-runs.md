---
name: Rerun only invalid runs under a new id; keep valid model failures
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
A run enters the result table only if valid on every eligibility flag, else aggregation fails. Rerun only invalid infrastructure or evaluator runs, under a new run id, keeping the old record; never rerun a valid model failure.

## Sources
- sources/repos/KaituoZhang__AsynCodeBench.md: docs/RESULT_VALIDITY.md and aggregate_model_task_results.py (unmeasured)

## History
- 2026-11-17 b97: created from the AsynCodeBench repo study
