---
type: problem
name: work split across agents
aliases: []
status: proposed
---
When work is split across several agents, their changes conflict or overwrite each other, or the split costs more without a better result.

## Ideas
- cap-parallel-agents-at-the-constraint
- deliver-messages-when-agent-idle
- fan-out-only-for-separable-work
- parallel-tasks-collide-in-shared-files

## History
- 2026-11-16 f-b43: accepted from hubs/proposed (verifier b43, hub proposal): parallel-tasks-collide-in-shared-files and fan-out-only-for-separable-work fail by splitting work, which neither missing-information nor wasted-model-calls covers; verifier's neutral wording drops 'than one agent would for less success', which holds only for bounded tasks; unsigned
