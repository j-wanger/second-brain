---
name: An enforcing hook reads input leniently and fails with the block code
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
In an enforcing hook, read the harness input leniently, emit the verdict strictly, and on any error exit with the code the harness treats as a block, not a non-blocking error.

## Sources
- notes/items/gh-eqtylab-cupcake.md: the note's rule drawn from issue #117 (exit 2 blocks in that harness)

## History
- 2026-11-16 b36: created from Cupcake
