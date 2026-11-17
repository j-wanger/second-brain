---
name: A check-edit detector saw none of the labelled bypass or sabotage runs
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A trace checker that flags edits to the check flagged none of 262 runs labelled as bypassing constraints, hardcoding answers or sabotage: such misbehaviour mostly does not take the form of editing the check.

## Sources
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: results/README.md, METR MALT; reported as a coverage limit, not a miss rate; runs not hand-checked; preliminary

## History
- 2026-11-17 b89: created from agent-trace-integrity repo note; scoring the checker on labelled wrong runs showed what it cannot see
