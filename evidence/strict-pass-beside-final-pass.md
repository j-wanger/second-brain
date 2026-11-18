---
name: "A final-state pass hides breakage that later healed"
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
In a multi-step run, a final-state pass hides a step that delivered nothing when asked or broke a test that later healed. Report a strict per-step score beside it; the difference is a healing gap.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: BOBA-bench reports pass and strict per chain; pass minus strict is the healing gap, and strict without pass also occurs (unmeasured)

## History
- 2026-11-18 c: demoted from idea strict-pass-beside-final-pass: 'Report a strict per-step score beside it' is an extra diagnostic on top of 'in a multi-turn run, judge what holds at the end'; score-final-state still decides what is credited.
