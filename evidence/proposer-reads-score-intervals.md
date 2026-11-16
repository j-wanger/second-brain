---
name: Show the proposer each variant's score as a median with a bootstrap interval
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Give the agent proposing new variants each variant's fitness as a median with a 95% bootstrap confidence interval, not a single number.

## Sources
- notes/items/arxiv-org-abs-2408-08435.md: utils.bootstrap_confidence_interval; the fitness string is what the meta agent reads

## History
- 2026-11-16 b41: created from the ADAS paper
