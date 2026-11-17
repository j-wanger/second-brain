---
name: Re-prompt a long task at each idle point with its objective as data
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At each point where the agent goes idle, re-prompt it with the objective wrapped in tags marked as data, plus fixed goal-mode rules, so a long task keeps going against the same goal.

## Sources
- notes/items/gh-narumiruna-pi-extensions.md: pi-goal buildContinuePrompt on agent_settled (unmeasured)

## History
- 2026-11-16 b53: created from pi-extensions
