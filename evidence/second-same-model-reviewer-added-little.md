---
name: A second same-model reviewer added little or lost accuracy
kind: finding
attached_to:
  - {to: same-model-swarms-fail-together, as: evidence+}
---
With one model throughout, two independent reviewers scored PR-review F1 0.503 against 0.495 for one, and 75% against 77% on LiveCodeBench; a citation-constrained reviewer-critic pair reached 0.533.

## Sources
- notes/items/arxiv-org-abs-2608-18167.md: single runs; F1 from a model judge

## History
- 2026-11-16 b64: created from Qiu and Gill's Adversarial Review paper
