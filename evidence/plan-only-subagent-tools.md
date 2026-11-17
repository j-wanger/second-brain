---
name: Give a planner sub-agent search tools and a plan-file editor only
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
A planner sub-agent gets only glob, grep and a file editor bound to the plan file, a prompt saying it cannot execute or change code, no UI-control tool, and its own summarizing condenser.

## Sources
- sources/repos/OpenHands__OpenHands.md: agent-server-adapter.ts planner spec, condenser max_size 100 and keep_first 6; unmeasured

## History
- 2026-11-17 b100: created from the OpenHands Agent Canvas repo study
