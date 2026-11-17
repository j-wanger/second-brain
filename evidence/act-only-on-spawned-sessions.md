---
name: An orchestrating agent may act only on sessions it started
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Let an agent prompt, interrupt or delete only sessions it started, never its own, with the allowlist held in process memory so a restart forgets it and fails closed; keep waits under the client's tool timeout.

## Sources
- sources/repos/Ark0N__Codeman.md: src/mcp-server.ts: 45 s default wait, 600 s ceiling; listing and reading stay open (unmeasured)

## History
- 2026-11-17 b88: created from the Codeman repo
- 2026-11-17 f-b88: verifier b88 (log 13232): moved from limits-outside-the-agent (budget and stop switch) to guard-the-boundary-out-of-reach: an allowlist of the sessions an agent may prompt or delete is a check before an irreversible action, held where the agent cannot switch it off
