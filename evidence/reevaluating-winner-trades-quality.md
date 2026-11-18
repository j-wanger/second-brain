---
name: Re-scoring the selected winner cuts overstatement but spends budget
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
In a simulated greedy search, re-evaluating the winner at evaluator noise 0.1 cut reported-minus-true from +0.228 to +0.078. With no noise it lowered the true quality found from 0.953 to 0.749, since re-evaluation spends budget.

## Sources
- sources/repos/shangliy__lineage-is-memory.md: benchmarks/evolution/README.md confirm table; no model: scalar quality, Gaussian noise, budget 60, 200 runs per cell

## History
- 2026-11-18 b155: created from the lineage-is-memory repo study
