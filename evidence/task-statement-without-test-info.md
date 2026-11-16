---
name: "Write task statements from the symptom, with no test names and no fix"
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
A model writing a task statement from the fix and its tests describes the failing behaviour and expected output, never names tests or frameworks, and never reveals the fix.

## Sources
- notes/items/gh-r2e-gym-r2e-gym.md: synthetic issue prompt in one environment generator; read, not run

## History
- 2026-11-16 b14: created from R2E-Gym
