---
name: A second same-model reviewer added little or lost accuracy
kind: finding
attached_to:
  - {to: same-model-swarms-fail-together, as: mixed}
---
With one model throughout, two independent reviewers scored PR-review F1 0.503 against 0.495 for one, and 75% against 77% on LiveCodeBench; a citation-constrained reviewer-critic pair reached 0.533.

## Sources
- notes/items/arxiv-org-abs-2608-18167.md: single runs; F1 from a model judge

## History
- 2026-11-16 b64: created from Qiu and Gill's Adversarial Review paper
- 2026-11-17 f-b64: also attached to same-model-swarms-fail-together as evidence- (verifier b64, log 9892): with one model throughout, a prompt change to the roles (the citation-constrained reviewer-critic pair) gained most, against the idea's 'prompted roles barely change this'
- 2026-11-18 x: attached both for and against same-model-swarms-fail-together; now one mixed attachment (owner ruling: mixed type)
