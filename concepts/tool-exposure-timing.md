---
name: When a tool becomes available is a choice of its own
aliases: [tool unlock after an event, delayed tool exposure]
kind: principle
parent: null
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: memory-timing-schedule, type: overlaps, why: "shared: the schedule of exposure (at start, after an event) is a design choice apart from the content; differs: there the thing exposed is memory, here a tool"}
  - {to: tool-interface-is-context, type: supports, why: "what the agent can call is context, so when it appears changes behaviour as its wording does"}
---
Whether a tool helps can depend on when it appears, not only whether it exists. The same tool given from the first step can hurt, while given after an event, such as repeated failed attempts, it can help.

## Implementations
- notes/items/arxiv-org-abs-2503-21557.md: debug-gym unlocks a pdb tool only after the fifth code rewrite, debug(5), beside giving it from step one and not at all (3 runs per cell)

## History
- 2026-11-17 b74: created from debug-gym; memory-timing-schedule covers the same schedule axis for memory only, so this is a partial overlap, not a refinement
