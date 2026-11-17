---
name: Write the list of intended tests before any test code
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Before writing test code, have the model write a JSON list of intended tests, each with a category (normal, boundary, exception, branch, state), inputs, expected value and rationale.

## Sources
- notes/items/arxiv-org-abs-2610-32548.md: prompts/java_intention_planning_plan.txt

## History
- 2026-11-16 b56: created from ObligBench
