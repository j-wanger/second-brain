---
name: Verifier runs with explicit checks found real errors the production verifier passed
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: evidence+}
---
Of 9 unplanted lines two verifier runs with explicit scope and attachment checks flagged, a recheck found 7 real errors the production verifier had passed and 1 correct; rechecked false alarms per lens run were 0 and 0.

## Sources
- sources/runs/exp-verifier-lenses.md: own run, follow-up recheck against production; one batch, one model family; the lens text was written after seeing that batch's misses; by log line 8 of 9 were real errors (three lines were one item), per the record's correction

## History
- 2026-11-19 b171: created from the follow-up of own run exp-verifier-lenses
- 2026-11-19 f-b171: Sources line notes the line-vs-item count (verify-b171, both runs)
