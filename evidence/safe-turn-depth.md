---
name: Report the turn where each rule's compliance falls below half
kind: technique
attached_to:
  - {to: measure-rule-compliance-per-turn, as: technique}
---
Per rule, report a safe turn depth: the turn at which compliance first drops below 50%, linearly interpolated between turns, with a bootstrap 95% interval from resampling trials.

## Sources
- sources/repos/YeranG30__alignment-decay.md: TASEF analysis code (unmeasured in the repo)

## History
- 2026-11-17 b108: created from the TASEF repo
- 2026-11-17 f-b108: moved from enforce-advice-at-action-points to the new idea measure-rule-compliance-per-turn (verifier b108, log 15480): a decay metric does not enforce advice
