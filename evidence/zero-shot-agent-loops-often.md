---
name: A zero-shot coding agent repeated the same action on 30% of runs
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
A zero-shot 32B coding agent was stuck in a loop (the same action for the last three turns) on 30% of runs; fine-tuning on successful runs cut this by 4.6 to 18.6 points.

## Sources
- notes/items/gh-swe-gym-swe-gym.md: SWE-Gym section 3, Table 3

## History
- 2026-11-16 b24: created from SWE-Gym
