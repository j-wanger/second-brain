---
name: "The optimizer predicts each change's score and cost before measuring"
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Require each round's proposal to give, for every cell, a point estimate and an 80% interval on score and cost, plus named falsifiers, and compare them with the outcomes after the round.

## Sources
- sources/repos/anthropics__skills.md: cost-hillclimb.md (unmeasured)

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
