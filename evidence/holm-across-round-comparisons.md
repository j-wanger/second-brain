---
name: Correct p-values across the variants compared in one round
kind: technique
attached_to:
  - {to: many-comparisons-inflate-the-best, as: technique}
---
When several variants are each tested against the same champion in one round, adjust their p-values across those comparisons (Holm, or Benjamini-Hochberg) before calling any a win. Testing each at p < 0.05 inflates false promotions.

## Sources
- notes/items/arxiv-org-abs-2608-13867.md: codeprobe's `holm_adjusted` corrects across pairwise comparisons; the note applies it to one-change variants tested against a champion
- notes/items/arxiv-org-abs-2608-20664.md: App. E; Holm correction across the preregistered comparisons
- notes/items/arxiv-org-abs-2607-12161.md: Benjamini-Hochberg runs over bootstrap surrogates in the analysis code
- notes/items/gh-kaleidophon-deep-significance.md: Holm step-down over sibling variants' sign-test p-values, with the running maximum the library omits; worth it only once a round tests more than about 3 variants

## History
- 2026-11-16 f-b18: created (verifier b18: Holm across one round's comparisons is a technique for many-comparisons-inflate-the-best; it had been folded into other Sources lines)
- 2026-11-16 b22: Sources line from deep-significance
