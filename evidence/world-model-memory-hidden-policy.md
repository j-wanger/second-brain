---
name: World-model memory recovered part of a hidden, changing policy while serving
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence+}
---
On a serving benchmark whose hidden policy changes across 8 windows, a world-model memory adapter scored 45.3 on hidden-policy tests against 18.8 prompt-only, 28.7 for the best published method, 4.5 with no learning and 89.2 given the policy.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: ServeLearnBench retail_l3, 624 serving requests, 537 held-out tests; GLM 5.3 Flash, one run each; leaderboard rows are published numbers, not rerun

## History
- 2026-11-17 b96: created from the Hermit repo's ServeLearnBench example
