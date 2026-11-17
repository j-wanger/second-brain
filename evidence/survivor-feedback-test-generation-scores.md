---
name: A three-part test-generation pipeline beat plain generation and search-based tools
kind: finding
attached_to:
  - {to: generated-test-oracles-fail-last, as: evidence+}
---
With surviving mutants listed in its prompt over four rounds, plus an intent summary and repair, a test generator reached mutation scores of 89.5% and 89.1%, against 77.9% and 69.9% for plain generation and 69.5% and 58.9% for EvoSuite.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen Table I, Llama-3.3 70B; three repeats ranged 88.0% to 91.1%; small method-level subjects; gain mixes three parts

## History
- 2026-11-16 b50: created from MutGen
- 2026-11-16 f-b50: renamed as a three-part pipeline result and dropped (verifier b50, log 7406): the bundle's gain is not evidence for feedback-names-the-failure; no idea covers test-generation pipelines (store_gap)
- 2026-11-16 f-fix-b51: restored and attached to the new idea generated-test-oracles-fail-last (verifier fix-b51, log 8305): verifier b50 asked to keep the numbers, and a 'no idea covers this' store_gap means new, not drop
