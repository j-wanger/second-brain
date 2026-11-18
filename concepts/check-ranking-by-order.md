---
name: Check a ranking weight by the order it produces
aliases: [ranking weights silently ignored, printed score versus order]
kind: principle
parent: null
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: check-a-setting-by-its-effect, type: overlaps, why: "shared: a configured value can be accepted and still change nothing that matters; differs: this one is ranking weights checked by result order, that one any setting"}
  - {to: check-the-scoring-instrument, type: borrows_from, why: "the same check of code that prints plausible numbers, applied to a search ranker rather than a grader"}
  - {to: hybrid-retrieval, type: supports, why: "a fused ranking depends on its configured weights actually ordering results"}
merged_into: check-a-setting-by-its-effect
---
A configured ranking weight can change the score a search prints without changing the order it returns. Check a weighting by the order of results it produces, not by the scores.

## Implementations
- notes/items/gh-tobi-qmd.md: a full-text index sorted by its default rank ignored column weights; qmd sorts by the weighted expression explicitly (toy table, unmeasured on a live index)

## History
- 2026-11-16 f-b8: created from qmd (verifier b8: the weights finding had no idea to attach to); weights-change-only-printed-score attached
- 2026-11-16 b24: grader-fixes-kept-the-ranking (evidence+) attached from Red-Teaming the Grader; statement unchanged
- 2026-11-17 f-b78: overlaps relation to the new idea check-a-setting-by-its-effect (verifier b78, log 11913); statement unchanged
- 2026-11-18 c: merged into check-a-setting-by-its-effect: 'Check a weighting by the order of results it produces, not by the scores' is the same rule as 'Check a setting by the behaviour it changes', with ranking weights as the narrower example; check-a-setting-by-its-effect already lists it via weights-change-only-printed-score.
