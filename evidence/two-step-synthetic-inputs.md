---
name: Generate synthetic eval inputs from dimension tuples, then phrase them
kind: technique
attached_to:
  - {to: structured-synthetic-eval-inputs, as: technique}
---
One optional recipe for synthetic eval inputs: first tuples over chosen dimensions, then a separate prompt that phrases each tuple as a query. Its source claims, unmeasured, that one-step generation repeats phrasing.

## Sources
- sources/repos/hamelsmu__evals-skills.md: skills/generate-synthetic-data/SKILL.md; unstructured prompting gives generic happy-path examples; unmeasured

## History
- 2026-11-17 b130: created from the evals-skills repo study
- 2026-11-17 f-b130: moved from error-analysis-before-evaluators to the new idea structured-synthetic-eval-inputs (verifier b130, log 17941): error analysis is about reading traces, not generating inputs
- 2026-11-27 evaluation closeout: statement revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-idea-rewordings-2026-11-26.md); Atlas recording at the evaluation theme closeout.
