---
name: Block one stop near the context limit to demand a hand-off file
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
With native compaction off, a Stop hook measures context tokens from the transcript, blocks one stop and asks for a hand-off file. One harness accepts it on shape alone: rewritten, non-empty, under 24 KB, at least 3 headings.

## Sources
- notes/items/gh-2akouwu-reverify.md: rollover harness, read not run; the note calls the hand-off check shallow, and a receipt is written only when it passes

## History
- 2026-11-16 f-b44: created (verifier b44, missed): the rollover harness and its structure-only hand-off check entered the store nowhere
