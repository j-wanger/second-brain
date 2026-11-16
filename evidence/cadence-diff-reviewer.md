---
name: Review the agent's diff on a cadence and inject only high-importance findings
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A second model reviews the agent's diff every N tool calls or at turn end, after a deterministic pre-pass turns compiler diagnostics into findings without a model call; only high-importance findings are injected into the agent's context.

## Sources
- notes/items/gh-nicobailon-pi-subagents.md: opt-in watchdog in one pi extension; read, not run; the note rules it out as a grader since it is a model reviewer

## History
- 2026-11-16 b14: created from pi-subagents
