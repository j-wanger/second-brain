---
name: "Idempotency key: same key replays, changed arguments conflict"
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Give a mutating tool an optional idempotency key: a retry with the same key and arguments returns the original result without a second write, and the same key with different arguments returns a conflict error.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: send_message in messaging.rs; replay is flagged idempotent_replay; read, not run
- sources/repos/OrchestratorInc__agent-orchestrator.md: a mid-turn steer carries a client message id; after an uncertain result the caller reuses it and gets the recorded outcome without a second delivery; unmeasured
- sources/repos/manaflow-ai__cmux.md: a proposed fan-out of one prompt to N agents takes an optional operation_id; a retry returns the existing operation and never starts another child (proposal, unmeasured)

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
- 2026-11-17 b101: Sources line from the agent-orchestrator send command
- 2026-11-18 f-b139: verifier b139 (log 19101): Sources line from the cmux repo study, moved from an Implementations line on retry-only-on-the-cause
