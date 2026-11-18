---
name: Replaying a recorded flow without a model cost a small fraction of re-driving it
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Replaying a recorded verification flow deterministically, with no model, cost about 175 tokens per clean run and about 237 when catching a regression, against about 30,249 for a model re-driving the flow every run.

## Sources
- sources/repos/reticlehq__reticle.md: bench/METRIC.md; clean flows 4/4, selector-removal regressions 3/3, dead-handler regressions 2/2; the comparison figure comes from a gpt-4o run

## History
- 2026-11-18 b152: created from the Reticle repo study
