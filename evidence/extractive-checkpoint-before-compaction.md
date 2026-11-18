---
name: Write an extractive checkpoint before compaction, with code
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Before compaction, a hook writes a checkpoint note extracted from the session transcript by code, with no model call.

## Sources
- notes/items/gh-basicmachines-co-basic-memory.md: Basic Memory PreCompact hook; its hooks fail open, every error exits 0, so a failed checkpoint passes unseen (unmeasured)
- notes/items/gh-parcadei-continuous-claude.md: on automatic compaction the PreCompact hook parses the transcript into a handoff file and appends edited files and build pass/fail counts to a ledger; it cannot block the compact
- sources/repos/basicmachines-co__basic-memory.md: pre_compact keeps the opening request and recent turns with typed frontmatter for later recall; the design doc names a model summary as the intended default (unmeasured)
- sources/repos/parcadei__Continuous-Claude-v3.md: pre-compact-continuity.ts: on auto-compact the transcript parser writes a YAML handoff with goal, the in-progress or next pending todo, and done items, for the next session to load

## History
- 2026-11-16 b31: created from Basic Memory
- 2026-11-16 b60: Sources line from Continuous Claude; statement unchanged
- 2026-11-17 b116: Sources line from the Basic Memory repo note; statement unchanged
- 2026-11-18 b148: Sources line from the Continuous-Claude-v3 repo study
