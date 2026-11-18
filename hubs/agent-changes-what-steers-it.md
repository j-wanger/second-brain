---
type: problem
name: agent changes what steers it
aliases: []
status: agreed
---
When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it.

## Ideas
- agent-writable-state-is-attack-surface
- descendant-holds-the-handle
- edit-upstream-text-only-at-exact-anchors
- gate-consolidation-on-replayed-tasks
- gates-erode-redundant-safeguards
- hacks-spread-between-agents
- record-actor-of-every-action
- retry-only-on-the-cause
- review-instruction-file-edits
- selective-repair
- snapshot-before-destructive-action
- stall-detector-outside-the-loop
- turn-end-is-not-work-end
- write-provenance-gate

## Also relevant
- govern-agent-config-like-ci
- guard-fails-closed
- guard-the-boundary-out-of-reach
- lethal-trifecta
- limits-outside-the-agent
- records-out-of-the-agents-reach

## History
- 2026-11-16 s2: created in hub review v2, signed off
