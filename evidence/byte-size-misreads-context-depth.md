---
name: Transcript byte size misread context depth after compaction
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A plugin estimating context depth from transcript byte size was inflated by a compaction summary of about 190 KB.

## Sources
- notes/items/gh-anthropics-claude-code-issues-89733.md: seatbelt CHANGELOG v0.4.1
- sources/repos/dripston__seatbelt.md: session-start.js: two one-word messages and one compact measured ~118K estimated tokens; fixed by clearing depth state on compact

## History
- 2026-11-16 b44: created from Claude Code issue 89733 and the seatbelt plugin; a measure that printed a plausible number but tracked the wrong thing
- 2026-11-17 b122: Sources line from the seatbelt repo note
