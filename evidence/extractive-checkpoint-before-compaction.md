---
name: Write an extractive checkpoint before compaction, with code
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Before compaction, a hook writes a checkpoint note extracted from the session transcript by code, with no model call.

## Sources
- notes/items/gh-basicmachines-co-basic-memory.md: Basic Memory PreCompact hook; its hooks fail open, every error exits 0, so a failed checkpoint passes unseen (unmeasured)

## History
- 2026-11-16 b31: created from Basic Memory
