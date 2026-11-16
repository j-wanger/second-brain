---
name: An uncapped stop guard that blocked on its own bug looped for hundreds of turns
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
  - {to: guard-fails-closed, as: evidence-}
---
A shell bug (SIGPIPE under strict mode) hid the agent's done token from a stop hook; with unlimited blocks by default, it blocked 357+ iterations. A guard that blocks on its own error, uncapped, loops endlessly.

## Sources
- notes/items/gh-blader-taskmaster.md: one incident recorded in the repo's commit history; the installed copy still carried the strict-mode line

## History
- 2026-11-16 b14: created from Taskmaster
