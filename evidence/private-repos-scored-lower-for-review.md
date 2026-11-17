---
name: Review agents scored lower on company repositories than open ones
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
The best review agent reached 79.6% (comment track) and 64.2% (fix track) recall@5 on open repositories, at $2.97 and 9.8 minutes per task, but scores dropped up to 25.5% on two company monorepos.

## Sources
- notes/items/arxiv-org-abs-2610-13668.md: Section 4.3; recall only, precision not measured; 89% of hits in the top 3

## History
- 2026-11-16 b65: created from the code review agent bug-detection benchmark
