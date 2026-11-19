---
name: Give the agent a diff's file and hunk structure, the patch on request
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Expose a diff to an agent as its file and hunk structure by default, and return the raw patch text only when the agent asks for it.

## Sources
- notes/items/gh-modem-dev-hunk.md: hunk session review --json; --include-patch only when needed, per the skill; whether structure-first costs caught bugs is unknown

## History
- 2026-11-17 b73: created from the hunk repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): tool output shaped for the agent, detail on request
