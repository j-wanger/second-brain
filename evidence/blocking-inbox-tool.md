---
name: Make waiting for a peer a blocking tool call
kind: technique
attached_to:
  - {to: deliver-messages-when-agent-idle, as: technique}
---
For an agent CLI whose loop cannot be injected into, offer inbox delivery as a tool that blocks server-side until a message arrives (100 to 30000 ms), so waiting on a peer is an idle call, not a busy loop.

## Sources
- sources/repos/cooperbench__CooperBench.md: team_harness/mcp_server.py, Redis BLPOP; unmeasured

## History
- 2026-11-17 b120: created from the CooperBench repo study
