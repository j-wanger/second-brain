---
name: Route an outside agent's model calls through a logging bridge
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Point an external agent's model client at a proxy inside the sandbox that routes every model call through the eval and logs it as an event; the eval config, not the agent, sets the request options.

## Sources
- notes/items/gh-ukgovernmentbeis-inspect-ai.md: Inspect AI sandbox_agent_bridge, speaking OpenAI, Anthropic and Google APIs; read, not run

## History
- 2026-11-16 b24: created from Inspect AI
