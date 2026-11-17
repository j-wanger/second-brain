---
name: Feed past candidates to the model as short case cards
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Turn each past candidate into a short structured record: proposal name, lineage scores, sibling outcomes, matched lessons, the evaluation path it took and its partial and full results.

## Sources
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc Appendix E.4; in EvoAlloc the cards are decision-time context for the allocator; feeding them to the proposer or mutator is the note's proposal (unmeasured)

## History
- 2026-11-17 b77: created from EvoAlloc
- 2026-11-17 f-b77: Sources line says the cards feed EvoAlloc's allocator and that proposer use is the note's proposal (verifier b77, log 11825)
