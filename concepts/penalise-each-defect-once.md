---
name: A rubric penalises each defect in one dimension only
aliases: [defect partition across rubric dimensions, no double deduction]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
When a rubric scores several dimensions, assign each kind of defect to exactly one of them, so one flaw is not penalised twice.

## Implementations
- sources/repos/ALEX-nlp__OpenSkillEval.md: its judge rubrics send rendering flaws to Design, count a blank chart as missing content, and count overlapping but present text as complete (unmeasured)

## History
- 2026-11-17 f-b86: created (verifier b86, missed, log 12918): b86's store_gap said no idea covers a rubric assigning each defect to one dimension, which makes the outcome new; placed in misleading-scores
