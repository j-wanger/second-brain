---
name: Generate synthetic eval inputs from dimension tuples, then phrase them
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Generate synthetic eval inputs in two steps: first tuples over dimensions chosen to target failures, then a separate prompt that turns each tuple into a query. Generating both in one step gives repetitive phrasing.

## Sources
- sources/repos/hamelsmu__evals-skills.md: skills/generate-synthetic-data/SKILL.md; unstructured prompting gives generic happy-path examples; unmeasured

## History
- 2026-11-17 b130: created from the evals-skills repo study
