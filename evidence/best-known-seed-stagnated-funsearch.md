---
name: In FunSearch on bin packing, a best-known seed stagnated while a trivial structured seed kept improving
kind: finding
attached_to:
  - {to: seed-the-loop-with-a-draft, as: mixed}
---
In FunSearch searching adversarial bin-packing instances, a seed from the best known construction started high but stagnated quickly, while a trivial seed with structure started low and kept improving: a strong seed can cap a search loop.

## Sources
- sources/web/arxiv-2601-16849.md: Figure 3(d) only; evolutionary program search for adversarial instances, not an agent repair loop; the seeds were human-written, not one-shot model drafts

## History
- 2026-11-24 b188: created from the adversarial-instances FunSearch paper, a condition on seed-the-loop-with-a-draft
