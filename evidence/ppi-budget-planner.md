---
name: Plan gold and prediction counts from judge-gold correlation and costs
kind: technique
attached_to:
  - {to: surrogate-scores-cut-eval-labels, as: technique}
---
Before labelling, take the correlation between predictions and gold labels and the cost of each, and compute the cheapest pair of gold and prediction counts that reaches a target effective sample size.

## Sources
- notes/items/arxiv-org-abs-2301-09633.md: ppi_py ppi_power_analysis.py, ppi_power

## History
- 2026-11-17 b78: created from prediction-powered inference
