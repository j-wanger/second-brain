---
name: A reviewer-critic pair without citation rules scored below one reviewer
kind: finding
attached_to:
  - {to: quote-bound-judgment, as: evidence+}
---
On PR review, a reviewer plus free-text critic scored F1 0.457 against 0.495 for one reviewer: the critic confirmed hedges and speculative bugs (3 of 5 comments fabricated), and once dropped a real bug after an uncited rebuttal.

## Sources
- notes/items/arxiv-org-abs-2608-18167.md: single runs, no seeds or significance tests; F1 from a model judge

## History
- 2026-11-16 b64: created from Qiu and Gill's Adversarial Review paper
