---
name: Ordinary training found no attack in the binary blind spot
kind: finding
attached_to:
  - {to: graded-verdicts-when-judge-is-reward, as: evidence-}
---
A constructed exploit had a predicted 18.25-point gold gap with an identical grade table, but four searches found no natural blind attack in ordinary GRPO training.

## Sources
- notes/items/arxiv-org-abs-2609-35797.md: Sec 5; one policy model and one judge; the middle grade held about 17% of ratings

## History
- 2026-11-17 b82: created from Binarization Flattens the Score Space (arXiv 2609.35797); a limit: the blind spot is shown to exist, not to be found by ordinary training
