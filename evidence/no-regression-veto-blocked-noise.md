---
name: A no-regression veto rejected noise, including the only real gain
kind: finding
attached_to:
  - {to: replay-diff-regression-noise-or-drift, as: evidence+}
---
A byte-identical copy of the seed reported 4 regressions, and a rule vetoing any gain that drops a parent-passed task would have blocked the only accepted edit; at one trial a null edit gave paired delta -0.0833.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: docs/RESULTS.md; tau2 airline with one model; the null edit on 12 validation tasks at one trial

## History
- 2026-11-18 b156: created from the cap-evolve repo study
