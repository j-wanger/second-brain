---
name: Keep a supervisor's routine checks out of agents' inboxes
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A supervisor's routine liveness checks never become messages to the agents it watches; only actionable conflict notices reach their inboxes, through a bounded delivery budget.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: atc_delivery.rs; read, not run

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
