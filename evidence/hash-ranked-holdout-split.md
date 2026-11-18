---
name: Choose the holdout by hash, never from candidate scores
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Pick holdout units by ranking each on a digest of the campaign seed, the task package digest and the unit's id and content hash, so the split is fixed before scoring and selection cannot leak into it.

## Sources
- sources/repos/twaldin__hone.md: trusted/broker/src/promotion-holdout.ts; read, not run

## History
- 2026-11-18 b161: created from the hone repo note
