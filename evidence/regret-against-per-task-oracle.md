---
name: Report regret against a per-task oracle
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Beside the mean score, report cumulative regret against a per-task oracle that takes the best choice for each task, with reward as score minus a cost weight, to show what one fixed choice leaves on the table.

## Sources
- notes/items/arxiv-org-abs-2606-22902.md: Appendix A.2; reward = score - 0.1 x USD

## History
- 2026-11-17 b81: created from the Agent-as-a-Router paper (CodeRouterBench)
