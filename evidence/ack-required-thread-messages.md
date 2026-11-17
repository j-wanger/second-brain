---
name: Send agent findings as threaded messages that need an ack
kind: technique
attached_to:
  - {to: deliver-messages-when-agent-idle, as: technique}
---
Deliver agent-to-agent findings as thread messages with a subject, body, thread id and an ack-required flag; an inbox cursor advances only after a page is handled.

## Sources
- notes/items/gh-dicklesworthstone-mcp-agent-mail-rust.md: README coordination invariants; unmeasured

## History
- 2026-11-17 b84: created from MCP Agent Mail
