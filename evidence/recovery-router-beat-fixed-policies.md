---
name: A learned recovery router beat every fixed recovery policy
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
After a cheap model failed a code problem, always repairing from the error solved 0.275 of failures, always restarting differently 0.453, always escalating 0.686 at 7.22 m$, and a trained router choosing per problem 0.817 at 5.51 m$.

## Sources
- notes/items/arxiv-org-abs-2607-19338.md: CodeRescue Table 1; withdrawn at the company's request; code departs from the paper (escalate context, calibration margin); n=360, single-shot function-level code
- sources/repos/Qijia-He__agent-budget-control.md: README main table, n=360 held-out; at a 2.56 m$ budget the calibrated router solved 0.717 against 0.636 for a binary cascade at the same cost; no seeds or trial counts given

## History
- 2026-11-16 b51: created from CodeRescue
- 2026-11-16 f-b51: attachment to own-unchecked-output-compounds removed (verifier b51, log 7737): the reflect arm works from code that failed its tests with the exact error, not unchecked output
- 2026-11-17 b102: Sources line from the agent-budget-control repo (paper already stored)
