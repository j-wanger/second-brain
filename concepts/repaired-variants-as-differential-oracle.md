---
name: Repaired variants of a program serve as a differential test oracle
aliases: [variant-based differential testing, disagreeing-variant oracle]
kind: pattern
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: generated-test-oracles-fail-last, type: overlaps, why: "shared: the expected value is the weak point of model-generated tests; differs: here the oracle comes from model-repaired variants that disagree with the program, not from the model writing assertions"}
status: dropped
demoted_to: repaired-variants-as-differential-oracle
---
When a program passes its tests, have the model write repaired variants of it and use them as a differential oracle: inputs where a variant disagrees point to likely bugs. Treat this as a hint, not a grade.

## Implementations
- notes/items/arxiv-org-abs-2404-10304.md: TrickCatcher hunts tricky bugs in programs that already pass their suite; its oracle rule is the technique disagreeing-variant-oracle

## History
- 2026-11-16 f-fix-b59: created (verifier fix-b59, log 9672): TrickCatcher's finding and technique sat on independent-verifier, which verifier b55 ruled misplaced, with a store_gap that no idea covers differential oracles from repaired variants; PROCESS makes that outcome new
- 2026-11-18 c: demoted to technique repaired-variants-as-differential-oracle on union-of-checkers-catches-more: 'have the model write repaired variants of it and use them as a differential oracle' is one specific, single-study way to add a differently built checker to a passing suite, which union-of-checkers-catches-more covers ('Run several built differently and combine').
