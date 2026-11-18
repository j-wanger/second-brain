---
name: A trace judge emits leaf category, span, evidence and impact
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Have a model judge debug a whole agent trace against a fixed error taxonomy, exhaustively, emitting for each error the leaf category only, the span id of its first instance, the evidence and the impact, as JSON.

## Sources
- sources/repos/patronus-ai__trail-benchmark.md: TRAIL run_eval.py; resource abuse is located at its last instance instead (unmeasured)

## History
- 2026-11-18 b148: created from the TRAIL repo study
