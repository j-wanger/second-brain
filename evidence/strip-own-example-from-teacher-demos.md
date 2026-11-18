---
name: Remove the example being run from the teacher's own demos
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
When bootstrapping demos from a teacher's passing traces, strip the example being run from every predictor's demo list first, so the teacher cannot pass by reading its answer from context; restore the demos afterwards.

## Sources
- sources/repos/stanfordnlp__dspy.md: dspy/teleprompt/bootstrap.py and docs/docs/diving-deeper/bootstrap-fewshot-family.md (unmeasured)

## History
- 2026-11-18 b157: created from the DSPy repo study
