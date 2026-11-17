---
name: Replay saved real payloads to show a guard still fires
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Replay saved real hook payloads through the guard's decision function and confirm each expected block fires, since a broken guard that exits quietly looks the same as one with nothing to block.

## Sources
- notes/items/gh-eqtylab-cupcake.md: proposed by the note author, not run
- notes/items/gh-ryanalberts-best-of-agent-harnesses-tree-main-skills-rules-to-guards.md: feeds recorded calls to a fresh hook as harness JSON; up to 200 newest breaks per rule must block and up to 400 other calls must pass
- notes/items/gh-anthropics-claude-plugins-official-tree-main-plugins-hookify.md: proposed: each rule carries the incident input that should fire it and one that should not, and CI replays both through the real engine; not run

## History
- 2026-11-16 b36: created from Cupcake
- 2026-11-16 f-b47: Sources line from rules-to-guards (verifier b47, log 6980: logged but never written)
- 2026-11-16 b66: Sources line added from the hookify repo study
