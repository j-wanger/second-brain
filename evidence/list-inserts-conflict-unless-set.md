---
name: Two inserts at one list point stay a conflict unless the list is declared a set
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
When both sides insert at the same point of a list or section, keep it a conflict unless an explicit attribute declares the container a set whose order does not matter.

## Sources
- notes/items/gh-ataraxy-labs-weave.md: weave's weave-set attribute; read, not run

## History
- 2026-11-17 b82: created from the weave repo study
