---
name: A consumer told the exact contract change passed; a vague warning did no better than nothing
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
In a live contract migration between parallel agents, the up-front plan arm, which told the consumer the new field and conversion, passed 15/15; a vague warning that another agent may edit the file passed 0/15, like no coordination.

## Sources
- notes/items/arxiv-org-abs-2610-07261.md: NP-Bench Tier B; other models 0.60 and 1.00 at K=5; specificity not ablated from timing, and the live scorer uses regexes
- sources/repos/sumanyumuku98__Nerveplane.md: repo study of SWEEP-RESULTS.md and results.md; frontier 1.00 and Haiku 0.60 for the plan arm, 0.00 for vague warning and no coordination, K=5

## History
- 2026-11-17 b72: created from NP-Bench
- 2026-11-18 b158: Sources line from the Nerveplane repo study; statement unchanged
