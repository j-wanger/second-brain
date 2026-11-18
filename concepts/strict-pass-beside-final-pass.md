---
name: A final-state pass hides breakage that later healed
aliases: [healing gap]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: score-final-state, type: overlaps, why: "shared: a multi-step run is scored on what holds, not on any turn's pass; differs: this one adds that a final pass also hides steps that broke or delivered nothing when asked"}
  - {to: count-feedback-rounds, type: overlaps, why: "shared: a final pass hides a costly path to it; differs: that one counts correction rounds, this one per-step delivery and breakage"}
status: dropped
demoted_to: strict-pass-beside-final-pass
---
In a multi-step run, a final-state pass hides a step that delivered nothing when asked or broke a test that later healed. Report a strict per-step score beside it; the difference is a healing gap.

## Implementations
- sources/repos/amazon-agi__BOBA-bench.md: BOBA-bench reports pass and strict per chain; pass minus strict is the healing gap, and strict without pass also occurs (unmeasured)

## History
- 2026-11-17 b113: created from the BOBA-bench repository
- 2026-11-17 f-b113: outcome reclassified from new to partial (verifier b113, log 15931): reciprocal overlaps relations added on score-final-state and count-feedback-rounds; statement unchanged
- 2026-11-18 c: demoted to technique strict-pass-beside-final-pass on score-final-state: 'Report a strict per-step score beside it' is an extra diagnostic on top of 'in a multi-turn run, judge what holds at the end'; score-final-state still decides what is credited.
