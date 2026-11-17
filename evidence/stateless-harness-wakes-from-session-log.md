---
name: A stateless harness resumes a crashed session from its event log
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Keep the harness stateless: it writes every event to an append-only session log stored outside it. After a crash, a new harness wakes with the session id, reads the log and resumes from the last event.

## Sources
- notes/items/anthropic-com-engineering-managed-agents.md: Managed Agents splits session log, harness loop and sandbox; emitEvent, wake and getSession (vendor design, no crash-rate data)

## History
- 2026-11-16 b64: created from Anthropic's Managed Agents post
