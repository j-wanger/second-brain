---
name: Judge-scored relevance compaction bloated summaries and missed re-reads
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence-}
---
Against the default compaction, judge-scored relevance summaries were 4.7 times larger at the median (12,371 vs 2,567 tokens) and held 1 of 34 later re-read files whole; a bounded hybrid held 5 of 34. Neither shipped.

## Sources
- sources/repos/DevMortimer__pi-warden.md: 48 compactions in 1,521 sessions on one machine; coverage a mechanical presence test

## History
- 2026-11-17 b91: created from the pi-warden repository
- 2026-11-17 f-b91: reattached from deterministic-baseline-first (evidence+) to learn-the-context-policy (evidence-) (verifier b91, log 13582): the default it lost to is itself a model-written summary, so this is model against model and says nothing for code-before-model; a judged relevance policy did not beat the fixed default
