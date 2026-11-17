---
name: Block one stop near the context limit to demand a hand-off file
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
With native compaction off, a Stop hook measures context tokens from the transcript, blocks one stop near the limit and asks for a hand-off file.

## Sources
- notes/items/gh-2akouwu-reverify.md: rollover harness, read not run; its hand-off acceptance is the finding hand-off-accepted-on-shape-alone
- sources/repos/2akouwu__reverify.md: rollover_harness.py; default threshold 200k, re-arms 100k higher when no well-formed hand-off is written; hooks fail open, rollover fails closed

## History
- 2026-11-16 f-b44: created (verifier b44, missed): the rollover harness and its structure-only hand-off check entered the store nowhere
- 2026-11-16 f-fix-b47: statement narrowed to the method; the shape-only acceptance moved to its own finding hand-off-accepted-on-shape-alone (verifier fix-b47, log 7572)
- 2026-11-17 b86: Sources line from a second reverify note
