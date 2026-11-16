---
name: Scalar feedback made optimized prompts transfer worse
aliases: [verifier ablation]
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
In prompt optimization, collapsing per-criterion feedback to a scalar made held-out transfer negative. Coarse versus fine scoring and 3x repeated judging did not raise transfer; repetition only cut seed spread.

## Sources
- notes/items/arxiv-org-abs-2610-12601.md: four verifier configurations, two seeds each, re-scored on one held-out verifier (n=120)

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper
