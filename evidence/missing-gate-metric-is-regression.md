---
name: A gate whose metric is missing reports a regression
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a configured CI threshold's metric is missing, because its judge was skipped or errored on every case, report a regression rather than skip it; an error-rate gate stops a mean over few surviving cases from passing.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: skills/eval-run/scripts/score.py threshold checks and opt-in max_error_rate

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
