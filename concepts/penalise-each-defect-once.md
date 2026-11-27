---
name: "Avoid duplicating one defect's penalty across rubric dimensions"
aliases: ["no double deduction", "correlated rubric evidence"]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
When a rubric scores several dimensions, avoid duplicating the same penalty or treating correlated evidence as independent. One defect may legitimately affect several dimensions; explain those effects rather than forcing it into one.

## Implementations
- sources/repos/ALEX-nlp__OpenSkillEval.md: its judge rubrics send rendering flaws to Design, count a blank chart as missing content, and count overlapping but present text as complete (unmeasured)

## History
- 2026-11-17 f-b86: created (verifier b86, missed, log 12918): b86's store_gap said no idea covers a rubric assigning each defect to one dimension, which makes the outcome new; placed in misleading-scores
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md); aliases revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
