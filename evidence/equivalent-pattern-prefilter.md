---
name: Pre-filter known equivalent-mutant patterns by syntax rule
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Drop planted mutants that match known equivalent patterns by syntax-tree rule: a negation replaced by a null or undefined check, substring swapped for substr or slice, extra arguments the callee ignores. The authors expect about 40% removal.

## Sources
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus; the 40% is the authors' expectation, not measured
- notes/items/gh-sourcefrog-cargo-mutants.md: cargo-mutants never makes mutants likely to be equivalent or uncompilable, with a written reason each, such as never == to <

## History
- 2026-11-16 b25: created from LLMorpheus
- 2026-11-17 f-b71: verifier b71 (log 11028): Sources line from cargo-mutants, moved from the dropped written-do-not-mutate-list; statement unchanged
