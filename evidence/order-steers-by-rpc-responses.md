---
name: "Order queued prompts and steers by RPC responses"
kind: technique
attached_to:
  - {to: deliver-messages-when-agent-idle, as: technique}
---
Serialize queued prompts and mid-run steer messages by the agent's RPC responses, not by lifecycle events; a local steer stays cancellable until it reaches the agent's input.

## Sources
- notes/items/gh-tiann-hapi.md: promptQueue.ts and steerDispatcher.ts; unmeasured

## History
- 2026-11-17 b69: created from HAPI
