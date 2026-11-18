---
name: Judge each constraint separately at each turn
kind: technique
attached_to:
  - {to: measure-rule-compliance-per-turn, as: technique}
---
Judge multi-turn adherence turn by turn and one constraint at a time, at temperature 0, and take the last explicit final-verdict line, with a looser fallback pattern.

## Sources
- sources/repos/deep-spin__SEQUOR.md: multi_if/evaluation.py and best_judge; the judge prompt goes in a user message, since many models answer only those (unmeasured)

## History
- 2026-11-17 b121: created from the SEQUOR repo study
- 2026-11-17 f-b121: verifier b121 (log 16923): moved from score-each-demand to measure-rule-compliance-per-turn, which says score each rule at each turn
