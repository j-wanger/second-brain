---
name: Turning argument failures into tool guards moved single tasks
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Converting argument-level failures from failing rollouts into executable guards with actionable errors inside existing tools moved single tasks from 1/10 to 6/10, 3/10 to 9/10 and 2/10 to 10/10.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: docs/OPTIMIZATION_EXAMPLES.md; tau2 airline on a fit metric with no holdout, 10 trials per task, one model; the repo says per-task numbers at n=10 are for hypotheses only

## History
- 2026-11-18 b156: created from the cap-evolve repo study
