---
name: "With more chained stages, a final-only check collapsed while per-stage freezing degraded slowly"
kind: finding
attached_to:
  - {to: freeze-accepted-stages, as: evidence+}
---
Over 2, 3 and 4 chained stages, a final-only check recovered 0.529, 0.092 and 0.000 of failures while per-stage freezing recovered 0.950, 0.908 and 0.487, tracking the product of per-stage admit rates; the gap peaked at 3 stages.

## Sources
- sources/repos/veriker__admit-only-what-rederives.md: exp_z5/SYNTHESIS_KSWEEP.md; one model (claude-haiku-4-5), one task family; 2 and 3 stages are fresh n=120 runs

## History
- 2026-11-18 b162: created from a second note on the admit-only-what-rederives repo; the dose-response behind freezing-stages-beat-final-check
