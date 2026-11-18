---
name: One judge gives a continuous score to report and pass or fail to search
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
A model-judge metric returns its continuous score when evaluating, but pass or fail (score at least 0.66 by default) when an optimizer passes a trace, so the same judge reports quality and decides which traces count as successes.

## Sources
- sources/repos/stanfordnlp__dspy.md: dspy/evaluate/auto_evaluation.py and docs/docs/diving-deeper/metrics-and-evaluation.md (unmeasured)

## History
- 2026-11-18 b157: created from the DSPy repo study
