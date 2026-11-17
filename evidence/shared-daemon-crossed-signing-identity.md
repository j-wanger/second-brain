---
name: A shared agent daemon crossed signing identity between machines
kind: finding
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: evidence+}
---
Two desktop clients on one remote account overwrote each other's forwarded SSH agent in a shared agent daemon; existing sessions then signed through the other machine's agent, or hung.

## Sources
- notes/items/news-ycombinator-com-item-id-50422628.md: issue reports; whether forwarding is on by default is unverified

## History
- 2026-11-16 b48: created from the HN SSH-agent forwarding thread
