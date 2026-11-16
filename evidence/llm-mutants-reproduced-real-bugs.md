---
name: Model mutants reproduced real bugs in a small case study
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence-}
---
On 4 real JavaScript bugs, the model-based mutation tool each time produced the real bug or a mutant with the same test failures.

## Sources
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus case study on Bugs.js; only 4 bugs; fixed rule operators cannot simulate many real bugs, so the model step did what code could not

## History
- 2026-11-16 b25: created from LLMorpheus
- 2026-11-16 f-b25: attachment to deterministic-baseline-first changed from evidence+ to evidence- (verifier b25, log 3168): a model step doing what rule operators cannot argues for the model step, not for code first; statement unchanged
- 2026-11-16 b28: Sources line added, from the LLMorpheus repo
- 2026-11-16 m-b27: repaired merge damage from parallel lanes; duplicated Sources and History blocks joined into one item, every lane's lines kept; statement unchanged
- 2026-11-16 f-b28: LLMorpheus README Sources line removed (verifier b28, log 3627): a general realism claim does not support the 4-bug reproduction result
