---
name: Fit a trajectory to a judge's budget by cutting the agent's longest thoughts
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
When a trajectory exceeds the judge's token budget, replace the longest assistant reasoning blocks one by one with a placeholder, never the first, until it fits; actions and observations stay whole.

## Sources
- sources/repos/R2E-Gym__R2E-Gym.md: prepare_ef_verifier_input.py; unmeasured

## History
- 2026-11-17 b103: created from the R2E-Gym repo study
