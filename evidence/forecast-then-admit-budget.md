---
name: Forecast each round's cost and admit only what fits the budget
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Forecast each round's cost from the mean past cost of each call type, narrow the batch until the forecast fits the remaining budget, and stop when one candidate does not fit.

## Sources
- notes/items/arxiv-org-abs-2610-03675.md: controller.py _plan_iteration; the first round always runs so costs can be learned
- sources/repos/chchenhui__frugalevo.md: repo controller.py: per-tier mean observed call cost forecasts the round, and the candidate count narrows until it fits

## History
- 2026-11-16 b18: created from FrugalEvo
- 2026-11-17 b118: Sources line from the FrugalEvo repo; statement unchanged
