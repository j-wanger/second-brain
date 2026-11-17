---
name: Harness failures fell on one arm and flipped the verdict
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In a with-and-without-skill benchmark, harness failures fell almost only on the skill arm; 63 silently scored unknown-command cells flipped one agent's skill-versus-none verdict.

## Sources
- sources/repos/ControllableModel__SWE-Skills-Bench.md: the flip is stated in a code comment without numbers; the arm split is the note author's tally of the refused-report list, one row of which is the no-skill arm

## History
- 2026-11-17 b91: created from the SWE-Skills-Bench repository
