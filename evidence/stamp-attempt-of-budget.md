---
name: Show the model which attempt of its retry budget it is on
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count retries against a budget held by the framework, stamp each feedback part with the attempt and the maximum ("attempt 2 of 3"), raise an error once over budget, and count per-tool limits separately.

## Sources
- notes/items/gh-pydantic-pydantic-ai.md: retry accounting in one agent framework; read, not run

## History
- 2026-11-16 b14: created from Pydantic AI
