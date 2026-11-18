---
name: A generic severity rule brought a missed high finding to 2 of 3 runs
kind: finding
attached_to:
  - {to: better-contract-over-more-reasoning, as: evidence+}
---
Adding a generic rule that a proven wrong state from a public state query is a contract-boundary error got a review skill's target high finding at high severity in 2/3 runs and its medium target in 3/3.

## Sources
- sources/repos/kyy-logs__code-review-gate-skill.md: regression-suite contract-severity experiment; one case, 3 runs, model not stated, other cases not re-run

## History
- 2026-11-18 b136: created from the code-review-gate-skill repo study
