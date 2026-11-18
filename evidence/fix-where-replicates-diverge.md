---
name: "Fix the harness where replicate runs diverge"
kind: technique
attached_to:
  - {to: localize-the-edit-site, as: technique}
---
Where all runs act alike, the harness already sets the behaviour; where they diverge, it leaves a decision to chance, and that point is what to fix.

## Sources
- sources/repos/google-research__harness2.md: Harness2's proposer prompt names divergences such as one rollout writing a file the others did not, or one burning its budget on retries, and calls those points what to fix (unmeasured)

## History
- 2026-11-18 c: demoted from idea fix-where-replicates-diverge: 'where they diverge ... that point is what to fix' is one specific way to carry out 'locate the part of the skill or prompt behind a failure ... and edit only there', using replicate divergence instead of pass/fail contrast; one source.
