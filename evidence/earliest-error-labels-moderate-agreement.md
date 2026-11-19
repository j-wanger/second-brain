---
name: People labelling a failed run's earliest critical error agreed only moderately
kind: finding
attached_to:
  - {to: label-first-unrecoverable-step, as: evidence-}
  - {to: measure-labeller-agreement, as: evidence+}
---
Ten annotators labelling the earliest critical error in 200 failed agent runs agreed at Cohen's kappa 0.55, so the reference labels for locating a first error are themselves noisy.

## Sources
- notes/items/arxiv-org-abs-2509-25370.md: AgentDebug section 2.2; the paper calls it substantial

## History
- 2026-11-16 b50: created from AgentDebug
- 2026-11-19 b168: attached to measure-labeller-agreement as evidence+ (promotion pass): reference labels by people agreed only moderately, so their noise must be measured
