---
name: An audit found no confirmed grader defeats under a sealed hidden verifier
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
With grading in a separate container the agent never reached, an audit of 26,355 runs and 447,787 graded steps found zero confirmed grader defeats under its detectors; the only confirmed success was a transient oracle probe during a repair.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: grader-integrity audit; evidence under the audit's detectors, not proof all attacks fail; per-step records cover flagged steps only

## History
- 2026-11-17 b113: created from the BOBA-bench repository
