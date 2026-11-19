---
name: An action returns one line, with page state only on request
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Input tools return a one-line result and attach a fresh snapshot of the state only when the caller sets a flag that defaults to false, so the agent pays for state only when it needs it.

## Sources
- sources/repos/ChromeDevTools__chrome-devtools-mcp.md: includeSnapshot in src/tools/input.ts; the skill tells agents to leave it off unless they need updated page state

## History
- 2026-11-17 b90: created from the chrome-devtools-mcp repo
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): tool result shape with an opt-in state parameter
