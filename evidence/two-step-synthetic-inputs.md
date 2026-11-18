---
name: Generate synthetic eval inputs from dimension tuples, then phrase them
kind: technique
attached_to:
  - {to: structured-synthetic-eval-inputs, as: technique}
---
Generate synthetic eval inputs in two steps: first tuples over dimensions chosen to target failures, then a separate prompt that turns each tuple into a query. Generating both in one step gives repetitive phrasing.

## Sources
- sources/repos/hamelsmu__evals-skills.md: skills/generate-synthetic-data/SKILL.md; unstructured prompting gives generic happy-path examples; unmeasured

## History
- 2026-11-17 b130: created from the evals-skills repo study
- 2026-11-17 f-b130: moved from error-analysis-before-evaluators to the new idea structured-synthetic-eval-inputs (verifier b130, log 17941): error analysis is about reading traces, not generating inputs
