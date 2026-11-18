---
name: Verdicts from the p-value; the detectable effect describes the design
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Label a claimed gap from its p-value alone: clear below 0.005, marginal below alpha, otherwise not distinguishable. Report the minimum detectable effect as a property of the design, never as an underpowered verdict on the observed result.

## Sources
- sources/repos/rohithreddybc__agentstats.md: compare.py; judging the observed effect against the detectable effect is called the post-hoc power fallacy; library code, unmeasured
- conflicts with: underpowered-is-no-verdict

## History
- 2026-11-18 b153: created from the agentstats repo study
