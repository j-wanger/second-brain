---
name: "One supervisor rolls back to shadow first, then the kill switch"
kind: technique
attached_to:
  - {to: stage-harness-change-live, as: technique}
---
When a guard metric crosses its trigger (send p95 more than 5% over baseline), one supervisor first drops the change to shadow mode, keeping trace data, then uses the kill switch if still elevated after 2 minutes.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: docs/RUNBOOK-atc-rollback.md, scenario 2; unmeasured

## History
- 2026-11-24 b182: created from the mcp_agent_mail_rust repo study, item 26
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/7 (sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md; review/improving-the-harness-7-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
