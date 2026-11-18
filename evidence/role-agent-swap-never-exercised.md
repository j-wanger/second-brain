---
name: A worker swap showed no difference because no run used the new path
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Replacing seven role agents with one generic worker, on six fresh CLI tasks: all 36 frozen criteria passed and tokens were 303,830 vs 300,601, but every run chose direct main execution, so the new path never ran.

## Sources
- sources/repos/jisuzzzz__haechi.md: docs/worker-validation.md; one trial per task, cache uncontrolled, Claude execution not measured; the authors claim no effect

## History
- 2026-11-17 b134: created from the haechi repo study
