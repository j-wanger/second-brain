---
name: A dispatch hook nudges away from the heavy default subagent
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A pre-tool-use hook on subagent dispatch adds a one-line note when a general-purpose agent is dispatched for a job whose description names no tool server or skill, or blocks when configured. It fails open on parse errors.

## Sources
- notes/items/gh-mdalexandre-claude-code-lean-agents.md: hooks/lean_dispatch_nudge.py, blocking with exit 2 when LEAN_DISPATCH_BLOCK=1
- sources/repos/mdalexandre__claude-code-lean-agents.md: repo study; NEEDS_FULL matches mcp, mcps, skill or skills in the description

## History
- 2026-11-17 b74: created from claude-code-lean-agents
