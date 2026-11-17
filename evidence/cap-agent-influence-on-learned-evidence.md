---
name: Treat agents as strategic when learning from their signals
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
When a supervisor learns from signals agents emit, treat agents as possibly strategic: count keep-alives or acks without activity as contamination, cap one agent at 20% of a stratum's evidence weight, downweight bursts over 10 events a minute.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: atc_contamination.rs; core-crate library with no server call site found

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
