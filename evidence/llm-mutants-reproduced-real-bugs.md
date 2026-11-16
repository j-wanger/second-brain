---
name: Model mutants reproduced real bugs in a small case study
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
On 4 real JavaScript bugs, the model-based mutation tool each time produced the real bug or a mutant with the same test failures.

## Sources
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus case study on Bugs.js; only 4 bugs
- notes/items/gh-neu-se-llmorpheus.md: abstract: mutants resemble real bugs StrykerJS cannot produce; per-subject numbers unread

## History
- 2026-11-16 b25: created from LLMorpheus
- 2026-11-16 b28: Sources line added, from the LLMorpheus repo
