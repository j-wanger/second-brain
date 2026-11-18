---
name: Host cancel stopped runs with live child agents
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Cancelling a run with a live child agent stopped it in 7.258 s on one harness and 0.729 s on another, with all events delivered and a persisted stop acknowledgment; one probe per harness, timing includes a heartbeat wait.

## Sources
- sources/repos/owainlewis__machinist.md: docs/native-agents.md; replaying identity classification also cut apparent agents from twelve identities to three real ones; not a termination-latency benchmark

## History
- 2026-11-18 b148: created from the Machinist repo study
