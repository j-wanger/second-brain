---
name: Tier a supervisor's actions by risk
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Tier a supervisor's actions by risk: explore advisories on 10% of ticks, probes on 5%, reservation release never. Escalate advisory, probe, then release; release needs several independent evidence sources and is never repeated per agent per regime.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: atc_admissibility.rs and atc_effect_semantics.rs; core-crate library with no server call site found

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
