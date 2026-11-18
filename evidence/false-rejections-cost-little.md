---
name: Falsely rejecting correct work cost little completion
kind: finding
attached_to:
  - {to: flaky-results-mislead-agents, as: evidence-}
---
Falsely rejecting correct submissions with probability 0.1 to 0.5 left about 98% of the phantom repair rounds passing; rejecting one correct submission in ten cost at most 2 points of chain completion.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: noisy-supervisor arm, two models, 100 chains, one repair permitted, earlier protocol

## History
- 2026-11-17 b113: created from the BOBA-bench repository
