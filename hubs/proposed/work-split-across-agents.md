---
type: problem
name: work split across agents
---
When work is split across several agents, their changes conflict or overwrite each other, or the split costs more than one agent would for less success.

## Ideas that would sit under it
- parallel-tasks-collide-in-shared-files (separate tasks on one repository conflict at merge, mostly in shared bookkeeping files)
- fan-out-only-for-separable-work (sub-agents spawned on small bounded tasks raise tokens and runtime and lower success)
- single-writer-agents (also: several writers on one task conflict on unstated choices)
- cap-parallel-agents-at-the-constraint (b48: more agent lanes in flight than the shared reviewer, runners or CPU can serve only queue, with no faster delivery)

## Checked against
Closest existing hub, missing-information: "When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking." A merge conflict between two informed changes, or a fan-out that only spends more tokens, is not a guessed answer. Also checked wasted-model-calls: "When a model call does work that code, or idle time before the question, could do, you pay more, wait longer and get less predictable results." Extra sub-agents do model work another model call, not code, could do. This re-proposes parallel-work-collides (rejected b33 for lacking a second uncovered idea), now with fan-out-only-for-separable-work as that second idea.
