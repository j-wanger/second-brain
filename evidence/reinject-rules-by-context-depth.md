---
name: Re-inject rules after compaction, on resume and at depth steps
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Re-inject the project's rules on compaction and resume, and on prompt submit once past about 100K estimated tokens, then every 50K.

## Sources
- notes/items/gh-anthropics-claude-code-issues-89733.md: seatbelt hooks; its own README reports a null result on adherence
- sources/repos/dripston__seatbelt.md: the plugin's own code: triggers on compact and resume only, not cold start; first at 100000 estimated tokens, then every 50000, at least 10 turns apart

## History
- 2026-11-16 b44: created from Claude Code issue 89733 and the seatbelt plugin; rule memory on a trigger schedule
- 2026-11-17 b122: Sources line from the seatbelt repo note
