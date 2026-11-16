---
name: Score each constraint on every turn it applies, with the denominator
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Score every machine-checkable constraint on every turn where it applies, print the denominator, and split checks that need cross-turn retention (carry-over) from checks answerable from the current turn.

## Sources
- notes/items/neurips-cc-virtual-2026-172912.md: the authors' turn-level, opportunity-adjusted verifier

## History
- 2026-11-16 b12: created from the persistent constraint compliance audit
