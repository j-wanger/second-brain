---
name: Host cancel stopped runs with live child agents
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Cancelling a run with a live child agent stopped it in 7.258 s on one harness and 0.729 s on another, with all events delivered and a persisted stop acknowledgment; one probe per harness, timing includes a heartbeat wait.

## Sources
- sources/repos/owainlewis__machinist.md: docs/native-agents.md; one probe per harness; not a termination-latency benchmark

## History
- 2026-11-18 b148: created from the Machinist repo study
- 2026-11-18 f-b148: verifier b148 (log 19809): the identity-replay result (twelve identities to three agents) taken off the Sources line; a second measured result no idea covers cannot be parked on another finding; statement unchanged
