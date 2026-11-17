---
name: Write a goal so it survives replay after compaction
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Write a long goal's objective to survive replay after compaction: state-oriented, self-contained, idempotent, bounded, with explicit done evidence.

## Sources
- notes/items/gh-hkuds-nanobot.md: goal_runtime.md template; unmeasured

## History
- 2026-11-16 b60: created from the nanobot repo study
