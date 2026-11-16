---
name: Extra agents stopped paying once the single agent was strong
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Across 260 configurations on six agentic benchmarks, once the single agent scored above about 45%, extra agents gave negative returns. This predictor survived cluster-robust and Holm correction.

## Sources
- notes/items/arxiv-org-abs-2512-08296.md: Tables 14-15; the whole regression fits weakly (cross-validated R2 = 0.373, 0.413 with a task-grounded capability index) yet picked the best architecture in 87% of held-out configurations; do not copy the 45% threshold

## History
- 2026-11-16 b13: created from Towards a Science of Scaling Agent Systems
