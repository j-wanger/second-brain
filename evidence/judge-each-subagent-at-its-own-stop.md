---
name: Judge each subagent on its own records at its own stop
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Tag each edit and command record with the agent that made it. At a subagent's stop, judge it only on its own records; the parent's stop excludes subagents still running and adds a note instead.

## Sources
- sources/repos/BekirEfeoglu__proof-of-green.md: adapters/claude.cjs and common.cjs; a background subagent can outlive the turn that started it

## History
- 2026-11-17 b89: created from the proof-of-green repo note
