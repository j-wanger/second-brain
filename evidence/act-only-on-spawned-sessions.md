---
name: An orchestrating agent may act only on sessions it started
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Let an agent prompt, interrupt or delete only sessions it started, never its own, with the allowlist held in process memory so a restart forgets it and fails closed; keep waits under the client's tool timeout.

## Sources
- sources/repos/Ark0N__Codeman.md: src/mcp-server.ts: 45 s default wait, 600 s ceiling; listing and reading stay open (unmeasured)

## History
- 2026-11-17 b88: created from the Codeman repo
