---
name: Agent ability split additively into model and scaffold parts
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Across leaderboard agents on four coding benchmarks, agent ability fitted as model ability plus scaffold ability with no interaction term; held-out model-scaffold pairs were predicted at AUC 0.93, close to the oracle.

## Sources
- notes/items/arxiv-org-abs-2604-00594.md: paper 3.2.2 and Appendix C.5; dozens to over a hundred public leaderboard agents
- sources/repos/dariakryvosheieva__agent-psychometrics.md: model_scaffold_combine.py sums the model and scaffold abilities; a held-out pair needs its model and its scaffold each seen in training

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper
- 2026-11-17 b121: Sources line from the agent-psychometrics repo study
