---
name: Compact at a buffer scaled to the window and capped
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Compact when input tokens, tools included, reach the context limit minus max output minus a buffer: the larger of max output and (1 - 0.8) of usable space, capped at 15_000. Replace history with one summary after the system message.

## Sources
- sources/repos/continuedev__continue.md: extensions/cli/src/compaction.ts, AUTO_COMPACT_BUFFER_RATIO 0.8; unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
