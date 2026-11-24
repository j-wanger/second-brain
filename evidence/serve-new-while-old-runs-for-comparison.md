---
name: Serve the new path while the old one still runs for comparison
kind: technique
attached_to:
  - {to: stage-harness-change-live, as: technique}
---
Between shadow and cutover, add a compare stage: once shadow metrics pass fixed gates (equivalent results at least 75%, new-path errors under 1%, overlap at least 70%), users get new results while the old path runs, divergence logged.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: docs/RUNBOOK-search-v3-migration.md, FTS5 to V3 search migration; unmeasured

## History
- 2026-11-24 b182: created from the mcp_agent_mail_rust repo study, item 25
