---
name: Blocking rules cut action oscillation; non-blocking nudges did not cut dwelling
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
With blocking loop rules, runs showing action oscillation fell from 252 (50.4%) to 10 (2.0%) for one executor, while patterns met only by non-blocking messages, such as dwelling in one phase, stayed similar or rose.

## Sources
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: analysis/tables/inefficiency_patterns.md, SWE-bench Verified; counted by the same detectors that trigger the blocks, so blocking partly suppresses what is measured

## History
- 2026-11-17 b96: created from the LivePlan repo
