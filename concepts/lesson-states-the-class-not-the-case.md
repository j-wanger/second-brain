---
name: A lesson written from a correction states the class, not the case
aliases: [rule not exception]
kind: principle
parent: null
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
  - {hub: repeated-mistakes, role: also}
relations:
  - {to: fix-the-class-at-a-shared-point, type: overlaps, why: "shared: handle the class once instead of each case; differs: this is about the text of a learned lesson or rule, not a code fix at a shared point"}
  - {to: holdout-matches-the-claim, type: supports, why: "an exception list passes practice and fails unseen siblings, so only a held-out sibling shows whether the class was learned"}
---
When an agent writes a lesson or rule from a correction, it should state the class behind it, not the case. Learned memory tends to append each correction as an exception, which passes practice but fails unseen siblings.

## Implementations
- notes/items/arxiv-org-abs-2610-40758.md: CLR-Bench asks whether self-evolving state learns the hidden rule behind feedback or appends each correction as an exception; tasks let an exception list pass practice, but only the rule passes the test

## History
- 2026-11-16 b62: created from CLR-Bench (arXiv 2610.40758); fix-the-class-at-a-shared-point covers code fixes, not the text of learned lessons
