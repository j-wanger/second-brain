---
name: A stall detector inside the loop it guards cannot see the stall
aliases: [in-loop watchdog, silent watchdog]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: liveness-misjudged, role: primary}
  - {hub: agent-changes-what-steers-it, role: also}
relations:
  - {to: limits-outside-the-agent, type: overlaps, why: "shared: what bounds a run must sit outside it; differs: that one holds the agent's budget and stop switch, this one places harness code that detects a stall"}
  - {to: grader-surfaces-uncertainty, type: supports, why: "a detector that did not run reports nothing, which must not read as a clean result"}
---
A stall detector that runs inside the loop it guards cannot fire when that loop parks, so its silence shows only that it did not run, not that work is healthy. Detect such stalls from outside the loop.

## Implementations
- sources/repos/kirodotdev__KiroCrew.md: a tool-stall watchdog sat in the event read loop's except arm; when the consumer parked awaiting a permission answer, the generator froze and the watchdog never ran for the whole turn
- sources/repos/openai__symphony.md: an orchestrator outside the agent checks each run on every tick, kills one whose event stream has been silent past a stall timeout and queues a retry, and stops runs whose ticket left an active state (unmeasured)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
- 2026-11-18 b147: refined with the Symphony repo study; statement unchanged
- 2026-11-18 f-b135: primary hub moved to liveness-misjudged (verifier b135, log 18662, hub accepted); agent-changes-what-steers-it kept as also
