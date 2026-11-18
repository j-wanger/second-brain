---
name: Group test failures by traceback frames before judging them
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Before a model classifies test failures, group failures that abort at the same source locations in their tracebacks and judge each group once, so one broken fixture is not counted as many independent faults.

## Sources
- sources/repos/eth-sri__testsuitebench.md: failure_attribution.py root_cause_key; a broken session fixture reaches every dependent test through identical frames

## History
- 2026-11-17 b124: created from the TestSuiteBench repo study
- 2026-11-17 f-b124: moved from penalise-each-defect-once (rubric dimensions) to error-analysis-before-evaluators, beside group-failures-by-first-line (verifier b124, log 17226)
