---
name: Replay a new policy over recorded decisions before promoting it
kind: technique
attached_to:
  - {to: score-decisions-as-made, as: technique}
---
Before promoting a new decision policy, replay it read-only over recorded decisions and report which actions stay the same and which change; carry only the outcomes recorded, never fabricated counterfactual ones.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: ATC_POLICY_SIMULATION.md and the CLI's read-only snapshot

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
