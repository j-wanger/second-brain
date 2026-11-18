---
name: Where no stop hook exists, poll the log and inject
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Where the agent host exposes no writable stop hook, a wrapper polls the session log for task-complete events and pastes the continuation prompt into the same running process through its terminal.

## Sources
- sources/repos/blader__taskmaster.md: SKILL.md and docs/SPEC.md: an expect wrapper injects by bracketed paste into the same PTY (unmeasured)

## History
- 2026-11-17 b116: created from the taskmaster repo note
