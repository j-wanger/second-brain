---
name: Review the agent's diff on a cadence and inject only high-importance findings
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A second model reviews the agent's diff every N tool calls or at turn end, after a deterministic pre-pass turns compiler diagnostics into findings without a model call; only high-importance findings are injected into the agent's context.

## Sources
- notes/items/gh-nicobailon-pi-subagents.md: opt-in watchdog in one pi extension; read, not run; the note rules it out as a grader since it is a model reviewer
- sources/repos/nicobailon__pi-subagents.md: docs/watchdog.md; low and medium findings are kept for the user but out of model context, while severity still decides acceptance

## History
- 2026-11-16 b14: created from pi-subagents
- 2026-11-18 b144: Sources line from the pi-subagents repo
