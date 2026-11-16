---
name: The learner's run tool refuses test-split tasks
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
The learner's run tool refuses any task id outside the training and validation splits; only a separate evaluation command runs the test split.

## Sources
- notes/items/gh-infini-ai-lab-hermit.md: run_agent and hermit eval; the Meta-Harness proposer sees no validation or test results

## History
- 2026-11-16 b21: created from Hermit
