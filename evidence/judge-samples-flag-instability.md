---
name: Sample a judge several times and flag disagreement
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Sample a stochastic judge N times per case. Reduce numbers by the low median, an observed value, and booleans by strict majority with ties failing; mark the case stable only if every sample agreed and none errored.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: skills/eval-run/scripts/score.py

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
