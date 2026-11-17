---
name: Paired runs had diverged before the first intervention
kind: finding
attached_to:
  - {to: replay-diff-regression-noise-or-drift, as: evidence+}
---
Over 326 paired instances, a vanilla run and an advised run matched only about half as closely by actions as by phases before the advisor first spoke, so run-to-run randomness had already changed concrete actions.

## Sources
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: analysis/analyze_divergence.py, longest-common-subsequence similarity of the pre-intervention prefix, one run of one executor on SWE-bench Verified; actions compared strictly (type plus argument)

## History
- 2026-11-17 b96: created from the LivePlan repo
