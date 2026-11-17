---
name: Pick a supervisor's intervention by expected loss
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
A supervisor picks each intervention on another agent by expected loss over its belief about that agent's state; releasing a live agent's file reservations costs 100 against 1 for a dead one, and each decision logs the runner-up's loss.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: atc_engine.rs liveness loss table; read, not run

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
