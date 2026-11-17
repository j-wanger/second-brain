---
name: A bug-hunting swarm found far more bugs, at about the same yield per token inside the core
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A 45-agent swarm with a shared forum and arbiter found 266 bugs over about 27M tokens; independent agents found 21 over about 6.5M, 12 overlapping. Inside core directories the two were comparable per token.

## Sources
- notes/items/anthropic-com-research-multiagent-systems.md: Claude models only; no variance; about half the swarm's finds lay outside the core directories

## History
- 2026-11-16 b49: created from Anthropic's multi-agent systems survey
