---
name: Inject peers' newest broadcasts before every tool call
kind: technique
attached_to:
  - {to: shared-work-view-carries-coordination, as: technique}
---
In a multi-agent swarm, a pre-tool hook reads the 10 newest broadcasts from other agents in a shared table and injects them before every tool call.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: pre-tool-use-broadcast.ts (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
