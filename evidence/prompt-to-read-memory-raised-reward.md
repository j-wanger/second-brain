---
name: A model that skipped its memory gained when told to read it first
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Sonnet 4.6 often skipped reading its memory folder (reward 0.364); prompting it to read before answering raised reward to 0.641.

## Sources
- notes/items/anthropic-com-research-components-of-agent-memory.md: CL-Bench; model-dependent

## History
- 2026-11-16 b61: created from Anthropic's Components of Agent Memory note
