---
name: Wake an orchestrator only when the actionable set changed
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
On each heartbeat, code collects what an orchestrator could act on (waiting or errored children, undrained inbox records) and wakes it only when that set is non-empty and differs from the last delivered one.

## Sources
- sources/repos/asheshgoplani__agent-deck.md: conductor_heartbeat_tick.go, compared by fingerprint; unmeasured
- sources/repos/kirodotdev__KiroCrew.md: monitoring/decision.py returns NO_CHANGE with no model turn when the probe's fingerprint is unchanged; the agent is woken only on a new actionable change

## History
- 2026-11-17 b115: created from the agent-deck repo study
- 2026-11-18 b135: Sources line from the KiroCrew repo study; statement unchanged
