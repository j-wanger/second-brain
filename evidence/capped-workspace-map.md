---
name: "Load a workspace map capped in size, with a marker to look further"
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Render the workspace layout into the agent's instructions, capped at a fixed size (5000 characters), with a truncation marker telling the agent to list the directory for the rest.

## Sources
- notes/items/gh-openai-openai-agents-python.md: sandbox manifest renderer in one agent SDK; read, not run

## History
- 2026-11-16 b14: created from the OpenAI Agents SDK
