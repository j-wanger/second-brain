---
name: After compaction, send a short recovery note, not the full start context
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Tell start sources apart: on a fresh start send the full role context; after compaction or resume send only a two-line recovery note plus the one exit instruction workers most often forget.

## Sources
- notes/items/gh-gastownhall-gastown.md: Gas Town's prime command (unmeasured design)

## History
- 2026-11-16 b31: created from Gas Town
