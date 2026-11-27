---
name: Fit the step cap to the task, learning from all runs
aliases: [max turns, step limit choice]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: limits-outside-the-agent, type: overlaps, why: "shared: a cap on how long an agent runs; differs: that one says who holds the cap, this one where to set it"}
  - {to: cost-beside-accuracy, type: supports, why: "past the step count successes need, a higher cap mostly buys cost"}
---
Fit an agent's step cap to the task, stakes and budget, learning from successful, failed and capped runs: a cap below the need decides the result, and one far above mostly adds cost. With sparse evidence, use a provisional cap.

## Implementations
- notes/items/arxiv-org-abs-2610-35767.md: published diagnosis agents left cases unanswered at a fixed step cap
- sources/repos/sjarmak__codeprobe.md: a 50-turn cap collapsed reward on long coding tasks that needed far more turns; raising it recovered most of the loss
- sources/repos/OpenAgentEval__SWE-ABS.md: under a step budget, solves plateaued at a model-specific step count, so the limit mostly set cost

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: step/turn cap choice and output at the cap); the proposed second clause, answering at the cap, has no measured gain, so it stays in techniques and a bound, not the statement
- 2026-11-19 f-b168: verifier b168 (logs 22431, 22436-22440): the at-cap techniques went back to limits-outside-the-agent (and persist-state-before-context-loss), since what a run returns at its cap is not where the cap is set; no bound line on at-cap output was added; turn-budget-from-successes attached as technique
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/6 (sources/owner/2026-11-26-walkthrough-harness-engineering-6-models-effort-and-limits.md); reviewer-accepted wording (review/harness-engineering-6-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
