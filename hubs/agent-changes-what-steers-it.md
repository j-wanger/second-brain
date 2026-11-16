---
type: problem
name: agent changes what steers it
aliases: []
status: agreed
---
When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it.

## Ideas
- agent-writable-state-is-attack-surface
- limits-outside-the-agent
- selective-repair
- write-provenance-gate

## Also relevant
- lethal-trifecta

## History
- 2026-11-16 s2: created in hub review v2, signed off
