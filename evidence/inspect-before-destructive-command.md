---
name: Refuse a delete or script run the trajectory has not inspected
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Before a shell command runs, model-free guardrails refuse a destructive delete unless an ls -la appears earlier in the trajectory, and refuse running a script unless it was read first.

## Sources
- sources/repos/kenneth-ge__claybuddy.md: guardrails.py; fired 0 times on two of the paper's evals (unmeasured as a defense)

## History
- 2026-11-18 b135: created from the ClayBuddy repo study
