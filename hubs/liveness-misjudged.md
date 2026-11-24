---
type: problem
name: liveness misjudged
aliases: []
status: proposed
---
When a supervisor judges whether work is alive, stalled or finished from a signal that does not track it (a silent watchdog, a reused pid, a held pipe, a turn that ended with work pending), stalled work runs on unseen or live work is killed.

## Ideas
- descendant-holds-the-handle
- show-agent-state-while-attended
- stall-detector-outside-the-loop
- turn-end-is-not-work-end

## Also relevant
- no-silent-failure

## History
- 2026-11-18 f-b135: accepted from hubs/proposed (verifier b135, log 18662): stall-detector-outside-the-loop, descendant-holds-the-handle and turn-end-is-not-work-end share a supervisor misjudging liveness that no hub sentence covers; judge-liveness-by-process-identity and third-party-marker-shows-start-only stay under stale-or-conflicting-facts; proposal wording kept; unsigned
