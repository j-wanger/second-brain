---
name: "One supervisor's canary mode lets only lower-risk effects act"
kind: technique
attached_to:
  - {to: stage-harness-change-live, as: technique}
---
One supervisor stages go-live by the risk of its effects: shadow observes but emits nothing, canary sends only advisories and probes, and only live may force-release file reservations. Unknown or empty mode values fall back to shadow.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: crates/mcp-agent-mail-core/src/config.rs write modes; read, not run

## History
- 2026-11-24 b182: created from the mcp_agent_mail_rust repo study, item 27
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/7 (sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md; review/improving-the-harness-7-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
