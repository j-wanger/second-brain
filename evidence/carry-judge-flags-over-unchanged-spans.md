---
name: Carry a judge's earlier flag forward while its span is unchanged
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a model judge re-grades code at each checkpoint, carry an earlier flag forward, with shifted line numbers, if the diff shows its span unchanged and the judge did not re-flag it, so judge noise cannot erase a persistent issue.

## Sources
- sources/repos/SprocketLab__slop-code-bench.md: metrics/rubric/carry_forward.py; unmeasured

## History
- 2026-11-17 b105: created from the SlopCodeBench repo study
