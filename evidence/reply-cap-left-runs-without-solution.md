---
name: A 4096-token reply cap left 28% of an agent's runs without a solution
kind: finding
attached_to:
  - {to: thinking-can-eat-the-reply-cap, as: evidence+}
---
A coding agent's 4096-token output cap was its main failure: default reasoning used the budget on hard problems, so 28% of runs ended with neither text nor a tool call. Raising only the cap to 16000 gained +19.8 points.

## Sources
- sources/repos/tejasvi__self-improving-agents-textbook-baselines.md: repo study; cap-only seed is an exploratory arm on Haiku 5.5; under Haiku 4.5 the dominant failure was the agent process being killed

## History
- 2026-11-18 b158: created from the textbook-baselines repo study
