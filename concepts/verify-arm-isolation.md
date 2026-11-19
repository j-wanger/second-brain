---
name: Check from the trajectories that each experiment arm got only its intended context
aliases: [arm contamination check, baseline leakage]
kind: principle
parent: check-the-scoring-instrument
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
Before comparing experiment arms, verify from the trajectories that each arm received only the context it was meant to have, such as no aid reachable from the baseline, and fail or rerun contaminated trials.

## Implementations
- notes/items/gh-nicobailon-skill-diet.md: three calibration runs before every eval prove each arm sees only its own skill copy, or none
- notes/items/gh-benchflow-ai-skillsbench.md: no-skill trials that had skills mounted were found from trajectory evidence and graded by its strength

## History
- 2026-11-19 b169: created by the catch-all consolidation of check-the-scoring-instrument (review/consolidate/check-the-scoring-instrument.json): an arm receiving the wrong context, not a scoring-code fault, made these gaps; admission rechecked
