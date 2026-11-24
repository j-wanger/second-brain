---
id: improving-the-harness/6
theme: improving-the-harness
question: How to put a change live
status: proposed
ideas:
- check-own-instructions-current
- stage-harness-change-live
---
**Default:** Once a change passes offline, run it in shadow, logged while the current version acts; promote it only on numbers from real sessions; roll back when a guard metric, such as corrections or tool errors, worsens [[stage-harness-change-live]]. For a model judge's decision point, use three modes: off, shadow and active [[decision-point-off-shadow-active]].
**Why:** In shadow the current version still acts; a guard metric watched beside the goal metric gives a rollback trigger [[guard-metric-with-rollback]]. No stored finding measures it catching a regression.
**Changes when:** the store holds no condition; this rests on techniques only. Promotion numbers count only across like windows, evaluation's rule [[compare-like-windows]].

## History
- 2026-11-23: extracted verbatim from themes/improving-the-harness.md section 6; ideas placed by the principles dry run (review/principles/)
