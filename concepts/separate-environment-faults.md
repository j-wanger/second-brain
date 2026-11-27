---
name: "Separate environment causes from agent failures without erasing them"
aliases: [environment barrier, env-broken instance]
kind: principle
parent: check-the-scoring-instrument
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
Keep a failed outcome visible while investigating whether its environment could run the task. Attribute the cause to infrastructure, agent, both or unknown, and still count environment problems the product is expected to handle.

## Implementations
- notes/items/arxiv-org-abs-2510-11977.md: leaderboard log analysis flags environment barriers in failed runs; the note would tag agent versus environment failure before crediting a change
- sources/repos/hyang0129__onlycodes.md: an environment-fix loop reruns broken instances until each scores on the agent, not the setup

## History
- 2026-11-19 b169: created by the catch-all consolidation of check-the-scoring-instrument (review/consolidate/check-the-scoring-instrument.json): a broken task environment, not the scoring code, turns these runs into agent failures; admission rechecked
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
