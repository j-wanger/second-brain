---
name: Validation overstated a prompt-optimization gain 2.6 times
aliases: [winner's curse in prompt optimization, topic-disjoint held-out gain]
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
Reflective prompt optimization reported a validation gain of 0.202 against 0.079 on topic-disjoint held-out tasks. Across three seeds the held-out gain stayed significant (0.079 to 0.130) while the validation gap swung from 0.034 to 0.160.

## Sources
- notes/items/arxiv-org-abs-2610-12601.md: one deep-research agent, one optimizer, train 24 and validation 24; the authors read the swing as selection noise

## History
- 2026-11-16 b8: created from the topic-disjoint prompt-optimization paper
