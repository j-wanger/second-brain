---
name: Record the exact model input at every step
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Store, for each agent step, the exact message list sent to the model beside its raw response, action, observation and environment state, plus a config that reruns the task, so two variants' inputs can be diffed.

## Sources
- notes/items/swe-agent-com-latest-usage-trajectories.md: SWE-agent TrajectoryStep query field and replay_config; the whole file is rewritten each step, so size grows with steps squared (inferred)
- sources/repos/luci__luci-go.md: LUCI culprit analysis returns the exact prompt beside the model response in AnalysisResponse

## History
- 2026-11-16 b25: created from SWE-agent trajectories
