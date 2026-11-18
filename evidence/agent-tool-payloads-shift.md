---
name: Agent tool-call payloads change between versions, agents and models
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Tool-call payloads a hook sees shift with harness version, agent and model: one agent's Task tool became Agent, Glob and Grep arrived as Bash on one OS; another agent picked tools per model and used its own field names.

## Sources
- notes/items/gh-kornysietsma-tool-gate-hook.md: tool-gate-hook's documented payload traps for two agents
- notes/items/learn-chatgpt-com-docs-hooks.md: Codex reuses Claude Code hook field names, but its payload keeps Codex tool names (apply_patch, request_user_input) and shapes, and sets no CLAUDE_PROJECT_DIR; read in source, not run

## History
- 2026-11-16 b46: created from tool-gate-hook
- 2026-11-17 b85: Sources line from the Codex hooks study
- 2026-11-18 b136: Sources line added from the tool-gate-hook repo study
- 2026-11-18 f-b136: kornysietsma__tool-gate-hook line removed (verifier b136, log 18691): the b46 note line already holds the documented payload traps
