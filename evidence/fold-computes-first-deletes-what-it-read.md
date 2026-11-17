---
name: A fragment fold builds outputs first and deletes only what it read
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
When folding fragments into shared outputs, build every output in memory first so a failure touches nothing, delete only the fragment ids actually read, not by glob, and commit exactly the touched paths.

## Sources
- notes/items/gh-changesets-changesets.md: apply-release-plan; writes still come before deletes with no rollback, relying on git to undo (inferred)

## History
- 2026-11-16 b45: created from changesets
