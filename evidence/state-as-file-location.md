---
name: Keep shared state as file location, not a shared list
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Record which fragments were consumed by moving them to a folder, not in a shared list of ids, which would itself be a conflict hotspot.

## Sources
- notes/items/gh-changesets-changesets.md: v3 packages/pre replaced the consumed-id list in pre.json with moving files

## History
- 2026-11-16 b45: created from changesets
