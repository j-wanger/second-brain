---
name: Count environment faults apart from agent failures
aliases: [environment barrier, env-broken instance]
kind: principle
parent: check-the-scoring-instrument
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
---
Before counting a failure against the agent, check that its environment could run the task. Label each failure as environment or agent fault and report environment faults apart; a broken setup otherwise scores as agent failure.

## Implementations
- notes/items/arxiv-org-abs-2510-11977.md: leaderboard log analysis flags environment barriers in failed runs; the note would tag agent versus environment failure before crediting a change
- sources/repos/hyang0129__onlycodes.md: an environment-fix loop reruns broken instances until each scores on the agent, not the setup

## History
- 2026-11-19 b169: created by the catch-all consolidation of check-the-scoring-instrument (review/consolidate/check-the-scoring-instrument.json): a broken task environment, not the scoring code, turns these runs into agent failures; admission rechecked
