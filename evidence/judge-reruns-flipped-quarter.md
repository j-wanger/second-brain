---
name: Identical reruns flipped a quarter of a model judge's states
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: deterministic-baseline-first, as: evidence+}
---
Identical reruns of a model judge (qwen3:32b, temperature 0, schema-constrained) flipped 25% of its judged states; the deterministic rule pair flipped 0%.

## Sources
- notes/items/arxiv-org-abs-2610-29143.md: Section 5

## History
- 2026-11-16 b65: created from the VeeReview build-verify pairs paper
