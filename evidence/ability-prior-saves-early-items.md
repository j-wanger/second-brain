---
name: A predicted-ability prior saved only the first few adaptive test items
kind: finding
attached_to:
  - {to: adaptive-eval-gain-is-early, as: evidence+}
---
In adaptive testing of agents, a predicted-ability prior started the ability error at 0.79, a level random task selection needed about 10 tasks to reach; all methods converged by about 40 tasks.

## Sources
- notes/items/arxiv-org-abs-2604-00594.md: paper 5.3, next task picked by Fisher information p(1-p)
- sources/repos/dariakryvosheieva__agent-psychometrics.md: repo README: to reach error about 0.5, Fisher selection with the predicted prior needs about 5 tasks, a weak prior about 15, random about 20; one split seed, 30 held-out pairs, other seeds fail the eligibility filter

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper
- 2026-11-17 b121: Sources line from the agent-psychometrics repo study
