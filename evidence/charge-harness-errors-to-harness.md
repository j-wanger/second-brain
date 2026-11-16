---
name: Charge harness errors to the harness; exclude infra errors with counts
aliases: [separate termination, grade and side-effect fields]
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Record termination, grade and side effects as separate fields. A harness error counts against the harness, while model and infrastructure errors are excluded with their counts published.

## Sources
- notes/items/gh-garrytan-g-harness-evals.md: the program's trial contract, with a frozen manifest and agent and grader in separate containers

## History
- 2026-11-16 b9: created from g-harness-evals
