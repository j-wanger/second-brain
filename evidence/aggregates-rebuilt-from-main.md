---
name: Generated aggregates are rebuilt from main by one actor
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Nobody merges generated aggregate files by hand: one actor recomputes them from main on every push, so contributors never edit them.

## Sources
- notes/items/gh-changesets-changesets.md: changesets/action resets a release branch to main and reruns version on every main push

## History
- 2026-11-16 b45: created from changesets
