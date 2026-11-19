---
name: A failed attempt shows a task is hard only if it spent real budget
aliases: [serious trial, quick exits settle nothing]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
Judge a benchmark task's difficulty by the budget a serious attempt spent, not by failure alone. A quick exit, such as a refusal, a clarification request or a setup error, settles nothing about difficulty.

## Implementations
- sources/repos/abundant-ai__swe-marathon.md: task review counts a task as hard only after a serious trial spends over 1 hour and 25M tokens; quick exits such as refusals or setup errors settle nothing (unmeasured)

## History
- 2026-11-17 f-b110: created (verifier b110, log 15602): the b110 store_gap said no idea covers judging task difficulty by the effort a failed attempt spent, so the outcome is new; the swe-marathon line moved here from grader-surfaces-uncertainty
- 2026-11-17 b116: timeouts-mostly-under-short-budgets (evidence+) attached from the SkillsBench repo note; statement unchanged
