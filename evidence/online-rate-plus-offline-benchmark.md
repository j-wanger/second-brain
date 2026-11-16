---
name: Pair a live online metric with an offline benchmark of annotated bugs
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Judge changes to a checker in two loops: online by the live rate of acted-on findings, offline on a benchmark of real code diffs with human-annotated bugs.

## Sources
- notes/items/cursor-com-blog-building-bugbot.md: the offline benchmark is not public

## History
- 2026-11-16 b34: created from the Bugbot post
