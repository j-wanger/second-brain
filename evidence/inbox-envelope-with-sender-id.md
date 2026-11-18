---
name: Inject every queued message as one delimited envelope with a typed sender
kind: technique
attached_to:
  - {to: deliver-messages-when-agent-idle, as: technique}
---
At each turn, inject queued messages from users, agents, systems and webhooks into the prompt in one shape: a JSON envelope with a typed sender id between fixed begin and end markers.

## Sources
- sources/repos/jonwiggins__optio.md: types/persistent-agent.ts formatMessageEnvelope; the inbox is drained into each fresh turn (unmeasured)

## History
- 2026-11-17 b134: created from the Optio repo study
