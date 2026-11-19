---
name: Audit an automated decider on a small sample of its verdicts
kind: technique
attached_to:
  - {to: remeasure-checker-on-change, as: technique}
---
Send a small random share of an automated decider's verdicts to an expensive deterministic recheck; a 1% sample gave 144,130 verified verdicts in 60 days.

## Sources
- notes/items/hackthology-com-flake-aware-culprit-finding-html.md: Sec. IV; the note suggests the same for auditing a grader (inferred, untested)

## History
- 2026-11-16 b39: created from the flake-aware culprit finding paper
- 2026-11-19 b168: attached to remeasure-checker-on-change as technique (promotion pass): the standing audit of a sample of live verdicts
- 2026-11-19 b169: moved from check-the-scoring-instrument to remeasure-checker-on-change (consolidation): keeps auditing a sample of live verdicts; already on remeasure-checker-on-change
