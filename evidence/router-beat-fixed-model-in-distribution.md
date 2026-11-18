---
name: A per-task model router beat fixed choices in distribution
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
In distribution, a per-task model router scored 49.98 against 47.50 for a best-model-per-dimension prior and 43.83 for always using Opus.

## Sources
- notes/items/arxiv-org-abs-2606-22902.md: Table 3; the released code replays cached picks of nine precomputed routers
- sources/repos/alphaXiv__agent-as-a-router-c4474ce1.md: baseline table ID column and the voter ablation; the reproduced hierarchical policy gives 50.14, tuned on train+val against val only for the voter, which has 196 missing scores, so not like-for-like

## History
- 2026-11-17 b81: created from the Agent-as-a-Router paper (CodeRouterBench)
- 2026-11-17 b112: Sources line from the agent-as-a-router repo study
