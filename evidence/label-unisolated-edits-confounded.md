---
name: "Label an edit's effect confounded when nothing isolates it"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
In reflection, give each changed component a verdict of helped, hurt, no observed effect or confounded. Prefer confounded when several changed at once with no isolating evidence; a demonstrated deterministic fix can stand on one run.

## Sources
- sources/repos/google-research__harness2.md: core/prompts.py: an invented attribution poisons the library for every later task; unmeasured

## History
- 2026-11-17 b129: created from the Harness2 repo study
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
