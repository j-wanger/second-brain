---
name: A canary mode lets only the low-risk effects act
kind: technique
attached_to:
  - {to: stage-harness-change-live, as: technique}
---
Stage a supervisor's go-live by the risk of its effects: shadow observes but emits nothing, canary sends only advisories and probes, and only live may force-release file reservations. Unknown or empty mode values fall back to shadow.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: crates/mcp-agent-mail-core/src/config.rs write modes; read, not run

## History
- 2026-11-24 b182: created from the mcp_agent_mail_rust repo study, item 27
