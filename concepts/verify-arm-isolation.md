---
name: "Check that each experiment arm got only its intended context"
aliases: [arm contamination check, baseline leakage]
kind: principle
parent: check-the-scoring-instrument
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
Before comparing arms, check setup, access and trajectories for whether each arm got only intended context; a clean scan is not proof. Repair and rerun, exclude transparently or narrow an affected result that cannot support its claim, keeping the original.

## Implementations
- notes/items/gh-nicobailon-skill-diet.md: three calibration runs before every eval prove each arm sees only its own skill copy, or none
- notes/items/gh-benchflow-ai-skillsbench.md: no-skill trials that had skills mounted were found from trajectory evidence and graded by its strength

## History
- 2026-11-19 b169: created by the catch-all consolidation of check-the-scoring-instrument (review/consolidate/check-the-scoring-instrument.json): an arm receiving the wrong context, not a scoring-code fault, made these gaps; admission rechecked
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
