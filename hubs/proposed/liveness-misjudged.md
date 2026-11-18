---
type: problem
name: liveness misjudged
---
When a supervisor judges whether work is alive, stalled or finished from a signal that does not track it (a silent watchdog, a reused pid, a held pipe, a turn that ended with work pending), stalled work runs on unseen or live work is killed.

## Ideas that would sit under it
- stall-detector-outside-the-loop (a watchdog inside the loop it guards is silent exactly when the loop stalls)
- descendant-holds-the-handle (a supervisor waiting on end of file stalls on a descendant still holding the pipe)
- turn-end-is-not-work-end (a runner reads turn end as work end and kills pending work)
- judge-liveness-by-process-identity (a bare pid reads a dead holder as alive once the pid is reused)
- third-party-marker-shows-start-only (a marker shows work started, never that it is still running)

## Checked against
Closest existing hub, agent-changes-what-steers-it: "When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it." That sentence is about state the agent writes steering it later; these ideas are about a supervisor misreading whether work is running at all, with no agent write involved. Also checked agent-oversteps-its-limits (an agent acting past a limit), which none of these involve.

## History
- 2026-11-18 b135: written; the new idea stall-detector-outside-the-loop had no hub whose failure fits and was placed under the closest one
