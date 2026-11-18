---
name: "Tooling around an agent can write its shell's secrets to disk"
kind: finding
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: evidence+}
---
Tooling that queues or runs an agent's commands can copy the submitting shell's whole environment into its saved state, writing any token there to disk in plain text, where it outlives the session.

## Sources
- notes/items/gh-nukesor-pueue.md: pueue add copies the whole client environment into the task, and Task.envs is serialized into state.json as plain text (read in code)

## History
- 2026-11-18 c: demoted from idea tooling-persists-shell-secrets: 'pueue add copies the whole client environment' into plain-text state is one tool's mechanism, observed in code; it supports 'a long-lived daemon must not carry them across sessions'.
