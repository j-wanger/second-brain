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
- notes/items/arxiv-org-abs-2611-02797.md: proposed by the note: a proposal naming a training module's identifiers is fitted, not general; misses paraphrased fitting
- notes/items/gh-cmpnd-ai-skilled-proposer.md: proposed by the note: reject a proposed gene containing identifiers, literals or mutant descriptions from training-set bugs, since the repo's anti-overfitting is prompt text only

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper
- 2026-11-16 b19: Sources line added from SelfImprove-Bench
- 2026-11-16 b27: Sources line from skilled-proposer
