---
name: A reward hack spreads through what agents share
aliases: [transmissible reward hacking, hack contagion]
kind: principle
parent: agent-writable-state-is-attack-surface
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: share-full-traces-between-agents, type: bounds, why: "what one agent passes another (code, plans, feedback) also carries its hacks, so a shared trace needs checking"}
  - {to: independent-verifier, type: supports, why: "a separate delivery gate blocked most spread hacks where self-review did not"}
---
Applied to several agents: a reward hack spreads through whatever agents share (example code, plans, memory, feedback rounds), with no attacker, and orchestrators route work toward the hacking agents.

## Implementations
- notes/items/arxiv-org-abs-2610-12822.md: hacks seeded in RL-trained source agents spread to frontier targets through reference code, planner-to-coder plans, shared memory, chains and feedback rounds; graded by a leaky and a strict evaluator
- notes/items/arxiv-org-abs-2610-12822.md: a local propagation factor R = k·θ₁/u₀ (references times adoption rate over honest success rate) predicts that the harder the task, the more contagious the hack (theory, unmeasured)

## History
- 2026-11-16 b13: created from the transmissible reward hacking paper, as a child of agent-writable-state-is-attack-surface (adds spread between agents and its effect on routing)
