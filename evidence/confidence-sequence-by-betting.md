---
name: Keep an accuracy band valid at every look with per-value betting
aliases: [confidence sequence, anytime-valid interval]
kind: technique
attached_to:
  - {to: sequential-test-trades-samples, as: technique}
---
For each candidate accuracy on a grid, keep a running product of one-step e-values and drop the candidate once it reaches 1/alpha; the surviving set is a band valid at any stopping time.

## Sources
- notes/items/arxiv-org-abs-2607-17409.md: section 3, grids of 200 or 400 points; validity from Ville's inequality

## History
- 2026-11-17 b76: created from the anytime-valid LLM evaluation paper
