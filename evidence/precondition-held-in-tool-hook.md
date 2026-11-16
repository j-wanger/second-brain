---
name: Hold a precondition in a tool hook, not the prompt
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Hold a precondition in a hook that runs before each tool call rather than in the prompt: block the agent's write and edit calls until git sync finishes, while still allowing reads.

## Sources
- notes/items/builders-ramp-com-post-why-we-built-our-background-agent.md: an OpenCode plugin on tool.execute.before; unmeasured

## History
- 2026-11-16 b34: created from the Ramp background agent post
