---
name: A flat score curve in self-improvement is not convergence
aliases: [plateau is not convergence, no N-rounds-without-gain stop rule]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: rescore-earlier-tasks-after-evolving, type: overlaps, why: "shared: track regressions on tasks already fixed; differs: this fixes the early failures as a denominator and diagnoses which stage of the loop stalled"}
---
A flat score curve in a self-improvement loop does not show convergence. Fix the early failures as a denominator, track repairs, relapses and new regressions, and diagnose which stage stalled before widening the search space.

## Implementations
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: no general N-rounds-without-gain threshold; unseen problems point to observation, similar proposals to proposal, offset gains to selection, repeated prediction misses to experience (unmeasured)

## History
- 2026-11-17 b95: created from the dsh-harness-evolution repo study (partial overlap with rescore-earlier-tasks-after-evolving)
- 2026-11-17 b127: refined; Implementations line from the GEPA repo study; statement unchanged
- 2026-11-17 b127: switching-optimizer-past-plateau (evidence+) attached from the GEPA repo study; statement unchanged
- 2026-11-17 b127: adaptive-optimizer-switching (technique) attached from the GEPA repo study; statement unchanged
- 2026-11-17 f-b127: GEPA line removed (verifier b127, log 17700): a run that stops after one proposal never produces a curve to misread as flat; the budget-sizing claim is its own idea, size-search-budget-in-proposals
