---
name: Project a call's cost first and downgrade when it exceeds the ceiling
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Before a multi-model call, project the panel-plus-judge cost. If it exceeds the per-query ceiling, take the cheapest single model instead of spending, and report the downgrade in the result.

## Sources
- sources/repos/ulab-uiuc__LLMRouter.md: custom_routers/fusion_gate/router.py; read, not run

## History
- 2026-11-18 b161: created from the LLMRouter repo note
