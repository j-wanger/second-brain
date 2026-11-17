---
name: Provision the sandbox only when a tool call needs it, and rebuild a dead one
kind: technique
attached_to:
  - {to: isolate-the-retry, as: technique}
  - {to: provision-sandbox-on-demand, as: technique}
---
Reach the sandbox through one execute(name, input) call and create a container only when a tool call needs one. A dead container returns a tool error the model may retry, and a new container is built from a recipe.

## Sources
- notes/items/anthropic-com-engineering-managed-agents.md: Managed Agents; the session survives a container death (vendor design)

## History
- 2026-11-16 b64: created from Anthropic's Managed Agents post
- 2026-11-17 f-b64: attached to the new idea provision-sandbox-on-demand as technique (verifier b64, log 9878)
