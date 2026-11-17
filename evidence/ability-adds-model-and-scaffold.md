---
name: Agent ability split additively into model and scaffold parts
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Across leaderboard agents on four coding benchmarks, agent ability fitted as model ability plus scaffold ability with no interaction term; held-out model-scaffold pairs were predicted at AUC 0.93, close to the oracle.

## Sources
- notes/items/arxiv-org-abs-2604-00594.md: paper 3.2.2 and Appendix C.5; dozens to over a hundred public leaderboard agents

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper
