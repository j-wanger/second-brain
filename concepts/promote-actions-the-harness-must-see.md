---
name: Promote an action to its own tool when the harness must see it
aliases: [bash first, dedicated tool for gating]
kind: tradeoff
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: agent-misuses-its-tools, role: also}
relations:
  - {to: tool-interface-is-context, type: overlaps, why: "shared: how an action is offered as a tool is a design choice; differs: that one shapes the tool for the agent, this one for what the harness can intercept"}
  - {to: guard-the-boundary-out-of-reach, type: supports, why: "a guard needs an action-specific hook; an opaque shell string gives it none"}
---
A shell tool gives an agent breadth but gives the harness only an opaque command string. Start with it; promote an action to a typed tool when the harness must gate, render, audit or parallelize it.

## Implementations
- sources/repos/anthropics__skills.md: agent-design.md: a dedicated tool gives the harness an action-specific hook with typed arguments it can intercept, gate, render or audit; rule of thumb, start with bash for breadth (unmeasured)

## History
- 2026-11-17 b114: created from the anthropics/skills repo study; no idea covered when to move an action out of a general shell tool
