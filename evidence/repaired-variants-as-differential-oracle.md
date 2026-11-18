---
name: "Repaired variants of a program serve as a differential test oracle"
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
When a program passes its tests, have the model write repaired variants of it and use them as a differential oracle: inputs where a variant disagrees point to likely bugs. Treat this as a hint, not a grade.

## Sources
- notes/items/arxiv-org-abs-2404-10304.md: TrickCatcher hunts tricky bugs in programs that already pass their suite; its oracle rule is the technique disagreeing-variant-oracle

## History
- 2026-11-18 c: demoted from idea repaired-variants-as-differential-oracle: 'have the model write repaired variants of it and use them as a differential oracle' is one specific, single-study way to add a differently built checker to a passing suite, which union-of-checkers-catches-more covers ('Run several built differently and combine').
