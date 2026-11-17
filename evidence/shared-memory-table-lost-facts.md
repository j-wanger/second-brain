---
name: Agents sharing one memory table lost facts that one agent per item kept
kind: finding
attached_to:
  - {to: single-writer-agents, as: evidence+}
---
Agents writing to one shared memory table kept 41 of 57 facts; one agent per contract kept 57 of 57.

## Sources
- notes/items/anthropic-com-research-components-of-agent-memory.md: concurrency result

## History
- 2026-11-16 b61: created from Anthropic's Components of Agent Memory note
