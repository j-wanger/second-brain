---
name: Bound what helper processes started for an agent hold
aliases: [language server memory management, helper process idle shutdown]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: limits-outside-the-agent, type: overlaps, why: "shared: a limit held by the host, not the agent; differs: that one is the agent's spend and stop switch, this one what helper processes its tools start keep open"}
---
Helper processes an agent's tools start, such as language servers, keep holding memory and files after the agent moves on. Cap what each holds, close idle parts, and shut them down after inactivity, restarting on demand.

## Implementations
- sources/repos/prateekmedia__pi-hooks.md: a language-server hook keeps at most 30 files open per server, closes idle files and shuts all servers down after 2 minutes of post-agent inactivity, restarting lazily (unmeasured)

## History
- 2026-11-18 f-b149: created (verifier b149, log 19951): b149's store_gap said no idea covers bounding helper processes' resources and limits-outside-the-agent is about budget and stop switches, which makes the outcome new; bound-language-server-footprint moved here as its technique
