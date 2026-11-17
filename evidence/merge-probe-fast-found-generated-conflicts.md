---
name: An in-memory merge probe was fast and found generated-file conflicts
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
On one scratch clone, each in-memory merge probe of a branch against main took 0.01 to 0.16 s; a branch 589 commits behind returned 5 conflicting files, two of them committed generated files.

## Sources
- notes/items/gh-clash-sh-clash.md: git merge-tree on one repository's branches; clash itself was not run

## History
- 2026-11-16 b45: created from the clash study
