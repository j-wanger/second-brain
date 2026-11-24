---
name: Roll back to shadow first, then the kill switch
kind: technique
attached_to:
  - {to: stage-harness-change-live, as: technique}
---
When a guard metric crosses its trigger (send p95 more than 5% over baseline), first drop the change to shadow mode, which keeps its trace data; if the metric is still elevated after 2 minutes, use the full kill switch.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: docs/RUNBOOK-atc-rollback.md, scenario 2; unmeasured

## History
- 2026-11-24 b182: created from the mcp_agent_mail_rust repo study, item 26
