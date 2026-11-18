---
name: A stall detector inside the loop it guards cannot see the stall
aliases: [in-loop watchdog, silent watchdog]
kind: principle
parent: null
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
relations:
  - {to: limits-outside-the-agent, type: overlaps, why: "shared: what bounds a run must sit outside it; differs: that one holds the agent's budget and stop switch, this one places harness code that detects a stall"}
  - {to: grader-surfaces-uncertainty, type: supports, why: "a detector that did not run reports nothing, which must not read as a clean result"}
---
A stall detector that runs inside the loop it guards cannot fire when that loop parks, so its silence shows only that it did not run, not that work is healthy. Detect such stalls from outside the loop.

## Implementations
- sources/repos/kirodotdev__KiroCrew.md: a tool-stall watchdog sat in the event read loop's except arm; when the consumer parked awaiting a permission answer, the generator froze and the watchdog never ran for the whole turn

## History
- 2026-11-18 b135: created from the KiroCrew repo study
