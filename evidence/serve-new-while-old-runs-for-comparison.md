---
name: "One rollout serves the new path while the old one still runs for comparison"
kind: technique
attached_to:
  - {to: stage-harness-change-live, as: technique}
---
One rollout adds a compare stage between shadow and cutover: once shadow metrics pass its gates (equivalent results at least 75%, new-path errors under 1%, overlap at least 70%), users get new results while the old path runs, divergence logged.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: docs/RUNBOOK-search-v3-migration.md, FTS5 to V3 search migration; unmeasured

## History
- 2026-11-24 b182: created from the mcp_agent_mail_rust repo study, item 25
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/7 (sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md; review/improving-the-harness-7-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
