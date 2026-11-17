---
name: Models judging a run's remaining cost were optimistic and saw failure late
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
  - {to: independent-verifier, as: evidence+}
---
Models' feasibility calls on partial trajectories correlated weakly with success (r about 0.35); all 20 model-environment pairs mostly underestimated remaining cost, and on failed runs models called the task feasible over 70% of the time after 60% of budget.

## Sources
- notes/items/arxiv-org-abs-2606-00198.md: Table 1; estimation offline on replayed prefixes, the working agent never saw the budget; Warehouse probes 50/50 by design

## History
- 2026-11-16 b67: created from BAGEN
