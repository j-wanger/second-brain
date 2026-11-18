---
name: Compact errors into context, drop them when resolved, escalate on a streak
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Append a caught error to the context as a compact event, remove it once resolved, and escalate to a human after about three consecutive errors.

## Sources
- notes/items/gh-humanlayer-12-factor-agents.md: factor 9; the repo calls the count a heuristic; unmeasured
- sources/repos/humanlayer__12-factor-agents.md: second study: factor 9 suggests an error counter per tool call, about 3 attempts, since repeated errors make the agent spin (unmeasured)

## History
- 2026-11-16 b60: created from the 12-Factor Agents repo study
- 2026-11-17 b131: Sources line from the 12-factor agents repo study
