---
name: Scope a branch check to the diff from main, not from HEAD
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Scope a branch-level check to the diff against main and exclude deleted files: a diff against HEAD sees only uncommitted edits, so on a branch with commits it finds nothing to check.

## Sources
- notes/items/testdouble-com-insights-keep-your-coding-agent-on-task-with-mutation-testing.md: the post's mutate script uses git diff HEAD; read from code, behaviour inferred

## History
- 2026-11-16 b54: created from Test Double's mutation-testing post
