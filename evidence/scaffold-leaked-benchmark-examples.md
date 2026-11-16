---
name: An official benchmark scaffold leaked examples into the prompt
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
An official benchmark scaffold put benchmark examples into the agent's prompt, and the leak was found only after the runs: a scaffold bug, not a model bug.

## Sources
- notes/items/arxiv-org-abs-2510-11977.md: Holistic Agent Leaderboard, the TAU-bench scaffold

## History
- 2026-11-16 b16: created from the Holistic Agent Leaderboard
