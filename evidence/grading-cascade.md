---
name: Grade with a cascade, model judge only for near misses
aliases: [answer gate cascade]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Grade an answer by deterministic substring match first, then a token-coverage router, and call a model judge only in the near-miss band. A wrong answer zeroes the reward before any softer criterion counts.

## Sources
- notes/items/arxiv-org-abs-2610-12601.md: the gated composite reward, section 3.2 and appendix C

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper
