---
name: Re-inject rules after compaction, on resume and at depth steps
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Re-inject the project's rules on compaction and resume, and on prompt submit once past about 100K estimated tokens, then every 50K.

## Sources
- notes/items/gh-anthropics-claude-code-issues-89733.md: seatbelt hooks; its own README reports a null result on adherence

## History
- 2026-11-16 b44: created from Claude Code issue 89733 and the seatbelt plugin; rule memory on a trigger schedule
- 2026-11-17 b122: Sources line from the seatbelt repo note
- 2026-11-17 f-b122: verifier b122 (log 16955): seatbelt repo Sources line removed; the earlier seatbelt line from notes/items/gh-anthropics-claude-code-issues-89733.md already backs this technique from the same plugin's hooks
