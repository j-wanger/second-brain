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
  - {to: induce-routines-from-successes, type: overlaps, why: "shared: a lesson is written in general form (routines with placeholders), not as the concrete case; differs: here the lesson comes from a correction and the failure is an exception list"}
  - {to: holdout-matches-the-claim, type: supports, why: "an exception list passes practice and fails unseen siblings, so only a held-out sibling shows whether the class was learned"}
---
When an agent writes a lesson or rule from a correction, it should state the class behind it, not the case. Learned memory can append each correction as an exception, which passes practice but fails unseen siblings.

## Implementations
- notes/items/arxiv-org-abs-2610-40758.md: CLR-Bench asks whether self-evolving state learns the hidden rule behind feedback or appends each correction as an exception; tasks let an exception list pass practice, but only the rule passes the test

## History
- 2026-11-16 b62: created from CLR-Bench (arXiv 2610.40758); fix-the-class-at-a-shared-point covers code fixes, not the text of learned lessons
- 2026-11-16 f-b62: overlaps relation to induce-routines-from-successes; abstract-over-concrete-memory attached as evidence+ and stronger-model-learned-from-feedback-alone as evidence-; second sentence changed from 'tends to' to 'can', since on the stronger model the methods learned the rule from feedback alone (verifier b62, logs 9530, 9539)
