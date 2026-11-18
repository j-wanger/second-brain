---
name: Later review rounds drop the plan
status: dropped
dropped_why: "verifier b112 (log 15842): review-rounds-until-nothing-new already holds repeated rounds fed with confirmed findings, with round 2 dropping the plan, from the same repo; a rival technique for the same loop"
kind: technique
attached_to:
  - {to: dont-prescribe-the-investigation, as: technique}
---
Repeat the review loop to raise recall (default 2 rounds); later rounds receive earlier confirmed findings but not the plan, which would otherwise cap coverage, and stop once an overall token budget is spent.

## Sources
- sources/repos/alibaba__open-code-review.md: agent.go round loop; the coverage-ceiling reason is the authors', unmeasured

## History
- 2026-11-17 b112: created from the open-code-review repo study
- 2026-11-17 f-b112: dropped (verifier b112, log 15842): a rival of review-rounds-until-nothing-new, which already records dropping the plan in later rounds; this source moved there as a Sources line
