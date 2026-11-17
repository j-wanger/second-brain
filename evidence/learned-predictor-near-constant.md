---
name: A learned lifetime predictor barely beat a constant
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A gradient boosting model on 25 features predicting pull-request lifetime had a mean absolute error of 32.6 h against 36.4 h for a constant mean model, only 11.8% better; the reminder and two rule filters did most of the work.

## Sources
- notes/items/arxiv-org-abs-2011-12468.md: Nudge, sections 5 and 8.2; per-repository models retrained on a two-year window

## History
- 2026-11-17 b83: created from the Nudge paper
