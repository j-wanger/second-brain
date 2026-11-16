---
name: Check a ranking weight by the order it produces
aliases: [ranking weights silently ignored, printed score versus order]
kind: principle
parent: null
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: check-the-scoring-instrument, type: borrows_from, why: "the same check of code that prints plausible numbers, applied to a search ranker rather than a grader"}
  - {to: hybrid-retrieval, type: supports, why: "a fused ranking depends on its configured weights actually ordering results"}
---
A configured ranking weight can change the score a search prints without changing the order it returns. Check a weighting by the order of results it produces, not by the scores.

## Implementations
- notes/items/gh-tobi-qmd.md: a full-text index sorted by its default rank ignored column weights; qmd sorts by the weighted expression explicitly (toy table, unmeasured on a live index)

## History
- 2026-11-16 f-b8: created from qmd (verifier b8: the weights finding had no idea to attach to); weights-change-only-printed-score attached
- 2026-11-16 b24: grader-fixes-kept-the-ranking (evidence+) attached from Red-Teaming the Grader; statement unchanged
