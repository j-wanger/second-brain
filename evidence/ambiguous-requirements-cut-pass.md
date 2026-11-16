---
name: Rewriting requirements to be ambiguous cut code pass rates
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
With tasks and tests held fixed, rewriting requirements to be ambiguous dropped Pass@1 by 7.22 points on average (16.25% relative); GPT-4 on BigCodeBench dropped about 29-30 points.

## Sources
- notes/items/arxiv-org-abs-2604-21505.md: Orchid RQ1, Pass@k with n=5; older models; examples were stripped from every requirement first, so part of the cost may come from missing examples (inferred)

## History
- 2026-11-16 b26: created from Orchid
