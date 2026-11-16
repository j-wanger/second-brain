---
name: Report cost beside accuracy, against cheap baselines
aliases: [cost-controlled comparison, Pareto frontier of cost and accuracy]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: ablation-ladder, type: overlaps, why: "shared: extra compute can pass for a feature's gain; differs: this keeps cost as a reported axis of every comparison, not one rung of an ablation"}
---
Report what each agent costs beside its accuracy, and compare it with simple baselines given the same budget. A higher score may come only from more calls, and cost can differ far more than accuracy.

## Implementations
- notes/items/arxiv-org-abs-2407-01502.md: AI Agents That Matter plots mean dollar cost against accuracy over five runs and keeps the agents no other beats on both
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench reports cost per kill-complete test; cost varied about 30-fold while adequacy did not follow it

## History
- 2026-11-16 b9: created from AI Agents That Matter; partial overlap with ablation-ladder (extra compute as a confound); simple-loops-match-complex-agents and joint-cost-search-cuts-cost attached; cost-per-correct-result also attached
- 2026-11-16 b9: run-cost-varies-2x and failing-runs-spend-more (evidence+) attached from the agent token consumption paper; statement unchanged
