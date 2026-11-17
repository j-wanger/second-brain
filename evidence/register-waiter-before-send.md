---
name: Register the waiter before sending the prompt
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
Make send-and-wait one call that registers the waiter before writing the prompt; a separate wait after the write can see the old idle state and return the previous turn as this turn's answer.

## Sources
- sources/repos/Ark0N__Codeman.md: src/web/routes/session-routes.ts (unmeasured)

## History
- 2026-11-17 b88: created from the Codeman repo
