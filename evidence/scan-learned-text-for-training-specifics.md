---
name: Scan learned text for training specifics before accepting it
aliases: [leak filter on reflective mutation]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Before an optimizer's proposed prompt enters the archive, a script scans it for training-split specifics (IDs, literals, expected values) and rejects or strips any hit, instead of detecting leaks after the fact.

## Sources
- notes/items/arxiv-org-abs-2610-12601.md: proposed by the note's author, citing filtering that forbids hardcoding task-specific values; the paper only detects leaks afterwards; unmeasured

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper
