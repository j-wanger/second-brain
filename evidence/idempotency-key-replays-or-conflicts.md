---
name: "Idempotency key: same key replays, changed arguments conflict"
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Give a mutating tool an optional idempotency key: a retry with the same key and arguments returns the original result without a second write, and the same key with different arguments returns a conflict error.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: send_message in messaging.rs; replay is flagged idempotent_replay; read, not run

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
