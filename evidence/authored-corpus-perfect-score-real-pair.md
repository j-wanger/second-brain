---
name: A perfect score on an authored corpus fell on real material
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
A duplicate matcher scored 100% merge recall and precision on an authored, blinded corpus in every host and model cell, but 20-36% recall (mean 26%) on one duplicate pair captured from a real review, bytes unchanged.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: one real duplicate pair, trial count not stated; one trial also made two false merges; the authors treat a perfect score as a corpus smell

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
