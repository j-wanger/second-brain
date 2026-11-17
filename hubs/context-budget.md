---
type: problem
name: context budget
aliases: []
status: agreed
---
When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs.

## Ideas
- bound-durable-records
- generation-unit-size-matters
- keep-loaded-context-small
- knowledge-moves-between-layers
- learn-the-context-policy
- one-unit-per-fresh-session
- persist-state-before-context-loss
- reset-context-to-break-fixation
- scaffolding-expires-with-the-model
- small-always-loaded-layer
- unknown-gaps-need-always-loaded-pointers

## Also relevant
- consolidate-tools-by-task
- reading-is-a-stage
- tool-interface-is-context

## History
- 2026-11-16 s2: created in hub review v2, signed off
