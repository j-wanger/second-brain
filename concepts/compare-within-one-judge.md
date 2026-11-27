---
name: "Compare conditions under common or reconciled scoring"
aliases: ["judge-conditional levels", "common scoring"]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
In one study, model judges agreed more on which condition was better than on score levels. Compare conditions under common scoring or established comparability; a second judge can help with meaningful uncertainty, but agreement is not proof.

## Implementations
- sources/repos/kruthof__driftbench.md: runs are scored under two common judges, and know-but-violate levels and the model ranking are reported as judge-conditional
- notes/items/arxiv-org-abs-2611-02566.md: strategy comparisons are paired by instance within each of three judges, which agree on direction but not level

## History
- 2026-11-19 b169: created by the catch-all consolidation of check-the-scoring-instrument (review/consolidate/check-the-scoring-instrument.json): three independent sources show judge choice moving levels, not the compared effect; admission rechecked
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-idea-rewordings-2026-11-27.md); aliases revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
