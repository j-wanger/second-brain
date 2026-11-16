---
name: Give an environment-fault judge the tool list and every error trace
kind: technique
attached_to:
  - {to: reflect-only-on-fixable-failures, as: technique}
---
Ask a separate judge whether the environment was at fault, and feed it the agent's tool list and all error events with their tracebacks, not only the final outcome.

## Sources
- notes/items/gh-metr-inspect-agents.md: METR's broken_env.py, which also asks whether the agent succeeded in the same call; unmeasured

## History
- 2026-11-16 b22: created from METR inspect-agents
