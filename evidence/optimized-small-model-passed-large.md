---
name: A small model with an optimized prompt beat a larger unoptimized one
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Optimizing a small model's prompt on its own runs, with a larger model reflecting, raised its score on a multi-check poem metric from 78.1% to 90.1%; the larger model unoptimized scored 82.4%.

## Sources
- sources/repos/stanfordnlp__dspy.md: docs/docs/getting-started/gepa-optimization.md; one tutorial run with no seeds, trials or dataset size stated; the metric is the authors' own checker

## History
- 2026-11-18 b157: created from the DSPy repo study
