---
name: A frozen, hashed promotion rule that reads intervals, not point scores
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Freeze and hash the promotion rule before search. Promote only when mean delta over standard error clears both the rule's minimum and a t critical value at tasks minus 1 degrees of freedom, with negative controls below the champion.

## Sources
- sources/repos/twaldin__hone.md: trusted/scoring/src/promotion.ts; trusted code the optimizer cannot route around; read, not run

## History
- 2026-11-18 b161: created from the hone repo note
