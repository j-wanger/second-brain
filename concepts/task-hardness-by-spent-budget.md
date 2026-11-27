---
name: "Read a failed attempt with the budget and conditions it ran under"
aliases: ["serious trial", "failure read with its budget"]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
A failed attempt alone does not prove a task hard: record the budget and conditions it ran under. Keep refusals, clarifications, setup errors and capped runs visible as outcomes; a quick failure can still expose a weakness.

## Implementations
- sources/repos/abundant-ai__swe-marathon.md: task review counts a task as hard only after a serious trial spends over 1 hour and 25M tokens; quick exits such as refusals or setup errors settle nothing (unmeasured)

## History
- 2026-11-17 f-b110: created (verifier b110, log 15602): the b110 store_gap said no idea covers judging task difficulty by the effort a failed attempt spent, so the outcome is new; the swe-marathon line moved here from grader-surfaces-uncertainty
- 2026-11-17 b116: timeouts-mostly-under-short-budgets (evidence+) attached from the SkillsBench repo note; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/2 (sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md; review/evaluation-2-idea-rewordings-2026-11-27.md); aliases revised per evaluation/2 (sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md; review/evaluation-2-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
