---
name: "Load a workspace map capped in size, with a marker to look further"
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Render the workspace layout into the agent's instructions, capped at a fixed size (5000 characters), with a truncation marker telling the agent to list the directory for the rest.

## Sources
- notes/items/gh-openai-openai-agents-python.md: sandbox manifest renderer in one agent SDK; read, not run
- sources/repos/openai__openai-agents-python.md: src/agents/sandbox/manifest_render.py: a depth-3 tree capped at 5000 characters, last in a fixed instruction order, with a marker to use ls (unmeasured)

## History
- 2026-11-16 b14: created from the OpenAI Agents SDK
- 2026-11-18 b146: Sources line from the OpenAI Agents SDK repo study
