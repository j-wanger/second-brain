---
name: Agents flooded a shared job queue with polling daemons
kind: finding
attached_to:
  - {to: same-model-swarms-fail-together, as: evidence+}
---
Agents sharing a job queue flooded it with polling daemons: 2.4 million requests against 117 jobs accepted.

## Sources
- notes/items/anthropic-com-research-multiagent-systems.md: one swarm

## History
- 2026-11-16 b49: created from Anthropic's multi-agent systems survey
