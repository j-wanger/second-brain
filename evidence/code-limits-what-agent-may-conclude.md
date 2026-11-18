---
name: Code computes which conclusions the evidence allows
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
Before a triage agent runs, code computes what it may conclude: a failure with zero jobs and no logs forbids root-cause inference, high severity and fix issues; a log window lacking a fault marker is flagged as likely missing it.

## Sources
- sources/repos/githubnext__gh-cao.md: cao-evolution-failures-investigator.md prefetch; read, not run

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
