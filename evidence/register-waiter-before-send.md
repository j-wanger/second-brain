---
name: Register the waiter before sending the prompt
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
Make send-and-wait one call that registers the waiter before writing the prompt; a separate wait after the write can see the old idle state and return the previous turn as this turn's answer.

## Sources
- sources/repos/Ark0N__Codeman.md: src/web/routes/session-routes.ts (unmeasured)
- sources/repos/Xpropel__Pi-Remote.md: the agent's send call is fire-and-forget and may emit the message-start event synchronously, so the delivery watch is registered before sending (unmeasured)

## History
- 2026-11-17 b88: created from the Codeman repo
- 2026-11-17 b108: Sources line from the Pi-Remote repo
