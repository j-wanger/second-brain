---
name: "Inspect where replicate runs diverge"
kind: technique
attached_to:
  - {to: localize-the-edit-site, as: technique}
---
Where replicate runs diverge, the harness may leave a decision to chance, making that point a candidate to inspect. Divergence does not prove a defect, and runs that all act alike can still be wrong.

## Sources
- sources/repos/google-research__harness2.md: Harness2's proposer prompt names divergences such as one rollout writing a file the others did not, or one burning its budget on retries, and calls those points what to fix (unmeasured)

## History
- 2026-11-18 c: demoted from idea fix-where-replicates-diverge: 'where they diverge ... that point is what to fix' is one specific way to carry out 'locate the part of the skill or prompt behind a failure ... and edit only there', using replicate divergence instead of pass/fail contrast; one source.
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
