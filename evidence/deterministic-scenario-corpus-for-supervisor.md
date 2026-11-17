---
name: Test a supervisor on a deterministic scenario corpus
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Test an agent supervisor on a corpus of named scenarios (silent, flaky, spoofed-liveness, drifting and restarting agents) replayed deterministically, without live LLMs or nondeterministic external services.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: atc_replay.rs scenario corpus; read, not run

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
