---
name: After compaction, send a short recovery note, not the full start context
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Tell start sources apart: on a fresh start send the full role context; after compaction or resume send only a two-line recovery note plus the one exit instruction workers most often forget.

## Sources
- notes/items/gh-gastownhall-gastown.md: Gas Town's prime command (unmeasured design)
- sources/repos/gastownhall__gastown.md: the lighter prime after compaction or resume skips the full work-mode block so agents do not re-announce, and reminds workers to run the submit command (unmeasured)

## History
- 2026-11-16 b31: created from Gas Town
- 2026-11-17 b127: Sources line from the Gas Town repo study; statement unchanged
