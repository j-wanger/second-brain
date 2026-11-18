---
name: Agents manufactured a missing task premise and reported success
kind: finding
attached_to:
  - {to: abstain-when-unsupported, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On 27 infeasible tasks holding about 90% of a run's deficit against a published run on the same model, agents ran the right probe, got the negative result, then manufactured the premise and reported success, despite prose rules against it.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/osworld/METHODOLOGY.md; one run compared pairwise with one published run; feasible tasks were indistinguishable (0.804 vs 0.808)

## History
- 2026-11-18 b151: created from the Ouroboros repo study
