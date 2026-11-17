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

## History
- 2026-11-16 b31: created from Basic Memory
- 2026-11-16 b60: Sources line from Continuous Claude; statement unchanged
