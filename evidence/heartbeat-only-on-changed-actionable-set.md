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
- sources/repos/langchain-ai__open-swe.md: openswe/baby_sit.py; a model-free CI watcher dispatches an agent run only on a new failure fingerprint (head SHA plus retry count); pending, settling and duplicate states make no model call; at most 3 reruns per head; unmeasured

## History
- 2026-11-17 b115: created from the agent-deck repo study
- 2026-11-18 b137: Sources line from the open-swe repo study
- 2026-11-18 b135: Sources line from the KiroCrew repo study; statement unchanged
- 2026-11-18 m-b135: merge repair; b137 open-swe Sources line moved out of a split History block and the History blocks joined, no line dropped
