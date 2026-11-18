---
name: Update a router's memory from cheap local checks
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
A model router keeps per-dimension, per-model quality scores, updated from local zero-cost feedback (a syntax check, at most 5 tests visible in the prompt) instead of ground truth, with one router call per task.

## Sources
- sources/repos/alphaXiv__agent-as-a-router-c4474ce1.md: src/routing/AGENT_ROUTER.py, a module outside the released headline policy

## History
- 2026-11-17 b112: created from the agent-as-a-router repo study
