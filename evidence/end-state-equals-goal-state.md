---
name: Grade by comparing the final state with an annotated goal state
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Reward 1 only if the final database equals the goal database, obtained by replaying the ground-truth actions on a fresh copy, and every required output string appears in the agent's replies. No model judge.

## Sources
- notes/items/arxiv-org-abs-2406-12045.md: tau-bench calculate_reward hashes the agent's final data and the replayed copy and compares them

## History
- 2026-11-16 b13: created from tau-bench
