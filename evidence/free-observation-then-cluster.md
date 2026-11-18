---
name: Classify turns with no model call; promote a cluster only at support
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
Classify each finished turn with no model call (user correction, tool error, incomplete, recovery), cluster turns by term overlap later, and make a cluster a candidate lesson only at support 3 within 7 days.

## Sources
- notes/items/gh-icyaaaww-dsh-soul.md: src/lesson.js and src/observe.js; nothing reaches the agent's context
- sources/repos/icyaaaww__dsh-soul.md: src/lesson.js and src/store.js; a stale cluster is not a recurring pattern; compilation still needs an explicit evolve run

## History
- 2026-11-16 b21: created from dsh-soul
- 2026-11-17 b132: Sources line added from the dsh-soul repository note
