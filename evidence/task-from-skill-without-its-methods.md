---
name: Write the task from the skill without restating its methods
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
When testing whether a skill document helps, generate each task from it under a rule not to restate its methods, so the no-skill arm does not receive them through the task text.

## Sources
- sources/repos/ControllableModel__SWE-Skills-Bench.md: task_generation_prompt.md; the test prompt also asks tests to separate a completed task from files that only look related

## History
- 2026-11-17 b91: created from the SWE-Skills-Bench repository
