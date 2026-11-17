---
name: The learner's run tool refuses test-split tasks
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
The learner's run tool refuses any task id outside the training and validation splits; only a separate evaluation command runs the test split.

## Sources
- notes/items/gh-infini-ai-lab-hermit.md: run_agent and hermit eval; the Meta-Harness proposer sees no validation or test results
- sources/repos/FoundationAgents__AFlow.md: evaluator.py reads the validate split during search; the test split loads only in a separate test mode

## History
- 2026-11-16 b21: created from Hermit
- 2026-11-17 b94: Sources line from the AFlow repo note
