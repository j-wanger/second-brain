---
name: Agent tool-call payloads change between versions, agents and models
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Tool-call payloads a hook sees shift with harness version, agent and model: one agent's Task tool became Agent, Glob and Grep arrived as Bash on one OS; another agent picked tools per model and used its own field names.

## Sources
- notes/items/gh-kornysietsma-tool-gate-hook.md: tool-gate-hook's documented payload traps for two agents

## History
- 2026-11-16 b46: created from tool-gate-hook
