---
name: Cascade merge methods from cheapest, verifying each result
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Run git's line merge first and keep a clean result that parses with no duplicate keys; else solve only conflict hunks, then a full tree merge, with a 10 s cap falling back to git.

## Sources
- notes/items/codeberg-org-mergiraf-mergiraf.md: src/merge.rs cascading_merge and src/main.rs; read, not run

## History
- 2026-11-17 b84: created from mergiraf
