---
name: Format rules decayed over 50 chat turns, most when added mid-conversation
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Averaged over 11 models, rules stated once at turn 1 lost 26 (one rule) and 38 (three rules) points by turn 50; adding a rule every 10 turns lost 65, replacing one every 10 lost 23, a random mix 27.

## Sources
- notes/items/arxiv-org-abs-2605-06353.md: SEQUOR Table 5; chat setting, output-format rules, small or mid-size models; some decay may be the runner's sliding window dropping the rule
- sources/repos/deep-spin__SEQUOR.md: repo README sets the regimes: one rule or three held, one replaced every 5 or 10 turns, rules added every 5 or 10 turns up to three, and a mix, over 50 turns

## History
- 2026-11-17 b84: created from SEQUOR
- 2026-11-17 f-b84: statement and name corrected (verifier b84, log 12766): the Add and Replace regimes introduce rules mid-conversation, so they are no longer labelled as rules stated once in the first turn
- 2026-11-17 b121: Sources line from the SEQUOR repo study
