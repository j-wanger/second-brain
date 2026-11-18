---
name: Most failures were wrong writes; rollouts with a guard refusal passed more
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
95% of failures (162/170) were wrong database writes; failing episodes ran longer (median 24 vs 16 messages) though only 1 of 170 hit the step cap; rollouts with a tool-guard refusal passed 0.767 vs 0.702 without.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: docs/MEASUREMENT_FINDINGS.md; tau2 airline, one model at temperature 0; the guard comparison is observational, and a refusal naming no valid alternative can push the agent into an unauthorized workaround

## History
- 2026-11-18 b156: created from the cap-evolve repo study
