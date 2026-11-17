---
name: Tell the agent in its prompt which services it can reach
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
Render the sandbox's reachable service URLs, written from the agent's point of view rather than the browser's, into the system prompt suffix, so the agent knows what it can reach without probing or guessing ports.

## Sources
- sources/repos/OpenHands__OpenHands.md: agent-server-adapter.ts RUNTIME_SERVICES block; unmeasured

## History
- 2026-11-17 b100: created from the OpenHands Agent Canvas repo study
