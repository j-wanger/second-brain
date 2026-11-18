---
name: Let the metric return feedback text beside the score
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
The metric returns a score plus textual feedback per component, and the reflection dataset is built per component from trace records of inputs, outputs and feedback, preferring a failed trace when one exists.

## Sources
- notes/items/gh-stanfordnlp-dspy.md: GEPAFeedbackMetric and make_reflective_dataset; without feedback the text falls back to the bare score; long tool results cut to 500 characters
- sources/repos/gepa-ai__gepa.md: the reflection prompt shows per-example inputs, outputs and feedback and asks the model to fold niche domain facts and generalizable strategies into the rewritten instruction (unmeasured)

## History
- 2026-11-16 b23: created from DSPy
- 2026-11-17 b127: Sources line from the GEPA repo study; statement unchanged
