---
name: Hidden tests moved aside were symlinked back into the agent's repo
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
An environment runtime moved its hidden tests out of the repo folder and then symlinked them back into it, so an agent in the same container could read the tests that grade it.

## Sources
- notes/items/gh-r2e-gym-r2e-gym.md: read in code (docker.py), not run

## History
- 2026-11-16 b14: created from R2E-Gym
