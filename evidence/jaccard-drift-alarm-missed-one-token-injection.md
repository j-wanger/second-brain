---
name: An uncalibrated prompt-drift alarm never flagged a one-token injection
kind: finding
attached_to:
  - {to: thresholds-need-provenance, as: evidence+}
---
A Jaccard prompt-drift alarm with uncalibrated 0.60/0.80 thresholds scored a one-token injection at 0.99 similarity and never flagged it.

## Sources
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build section 4.4, Table 5b

## History
- 2026-11-17 b84: created from the Rel(AI)Build control plane paper
