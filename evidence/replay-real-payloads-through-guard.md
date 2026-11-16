---
name: Replay saved real payloads to show a guard still fires
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Replay saved real hook payloads through the guard's decision function and confirm each expected block fires, since a broken guard that exits quietly looks the same as one with nothing to block.

## Sources
- notes/items/gh-eqtylab-cupcake.md: proposed by the note author, not run

## History
- 2026-11-16 b36: created from Cupcake
