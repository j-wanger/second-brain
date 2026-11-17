---
name: Use any prediction fixed before each query; it changes speed, not validity
kind: technique
attached_to:
  - {to: adaptive-eval-gain-is-early, as: technique}
---
In a sequential evaluation, guide sampling with predictions from past models only if each prediction is fixed before its query; then validity never depends on the prediction being good, only speed does.

## Sources
- notes/items/arxiv-org-abs-2607-17409.md: section 5.1, a Bayesian factor-model prediction updated online after each query

## History
- 2026-11-17 b76: created from the anytime-valid LLM evaluation paper
