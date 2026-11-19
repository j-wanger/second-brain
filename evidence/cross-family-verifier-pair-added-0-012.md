---
name: A cross-family verifier pair caught barely more than a same-family pair
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence-}
---
On 20 subtle planted ingest errors, pairs mixing a verifier run from another model family with a same-family run caught 0.787 against 0.775 for same-family pairs, a gain of 0.012, and raised false alarms per pair from 0 to 1.5.

## Sources
- sources/runs/exp-verifier-cross-family.md: own run, preregistered; one batch, 20 plants from one planting model, two other-family runs at default thinking with the diff given as files; wording and kind plants were caught by every run, capping the room for any gain
- conflicts with: cross-model-pair-union-beat-same-model-pair

## History
- 2026-11-18 b167: created from own run exp-verifier-cross-family
- 2026-11-18 f-b167: renamed (verifier b167: the old name said the other-family run added almost nothing to a same-family run, but a cross-family pair, 0.787, beat a single same-family run, 0.713; the 0.012 gain is over a same-family pair); statement and attachment unchanged
