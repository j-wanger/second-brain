---
name: Re-prompt a long task at each idle point with its objective as data
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At each point where the agent goes idle, re-prompt it with the objective wrapped in tags marked as data, plus fixed goal-mode rules, so a long task keeps going against the same goal.

## Sources
- notes/items/gh-narumiruna-pi-extensions.md: pi-goal buildContinuePrompt on agent_settled (unmeasured)
- sources/repos/jkeskikangas__pi-verified-goal.md: repo study, src/prompts.ts: each continuation re-sends the escaped objective with rules against narrowing success, weakening tests, and to map each requirement to evidence (unmeasured)

## History
- 2026-11-16 b53: created from pi-extensions
- 2026-11-17 b134: Sources line from the pi-verified-goal repo study
