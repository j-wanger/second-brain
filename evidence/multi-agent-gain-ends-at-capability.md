---
name: Extra agents stopped paying once the single agent was strong
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Across 260 configurations on six agentic benchmarks, once the single agent scored above about 45%, extra agents gave negative returns. This predictor survived cluster-robust and Holm correction.

## Sources
- notes/items/arxiv-org-abs-2512-08296.md: Tables 14-15; the whole regression fits weakly (cross-validated R2 = 0.373, 0.413 with a task-grounded capability index) yet picked the best architecture in 87% of held-out configurations; do not copy the 45% threshold
- sources/repos/ybkim95__agent-scaling.md: scripts/threshold_sign_match.py: the 0.45 cut-off matches the gain sign in 15 of 16 SWE-bench Verified and Terminal-Bench pairs (13 of 16 on the mean of four); over all 52 pairs the best cut-off, 0.41, matches 40, fitted on the same data

## History
- 2026-11-16 b13: created from Towards a Science of Scaling Agent Systems
- 2026-11-18 b164: Sources line from the agent-scaling repo study
