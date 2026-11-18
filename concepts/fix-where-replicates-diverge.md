---
name: Fix the harness where replicate runs diverge
aliases: [replicate variance as edit signal]
kind: principle
parent: localize-the-edit-site
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: small-gaps-need-intervals, type: borrows_from, why: "both read run-to-run spread; that one to qualify a score, this one to find what to edit"}
status: dropped
demoted_to: fix-where-replicates-diverge
---
Applied to repeated runs of one harness with no answer key: where all runs act alike, the harness already sets the behaviour; where they diverge, it leaves a decision to chance, and that point is what to fix.

## Implementations
- sources/repos/google-research__harness2.md: Harness2's proposer prompt names divergences such as one rollout writing a file the others did not, or one burning its budget on retries, and calls those points what to fix (unmeasured)

## History
- 2026-11-17 b129: created from the Harness2 repo study; localize-the-edit-site contrasts failing with passing runs, while this needs no outcome labels
- 2026-11-18 c: demoted to technique fix-where-replicates-diverge on localize-the-edit-site: 'where they diverge ... that point is what to fix' is one specific way to carry out 'locate the part of the skill or prompt behind a failure ... and edit only there', using replicate divergence instead of pass/fail contrast; one source.
