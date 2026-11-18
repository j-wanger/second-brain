---
name: An auto-claimed handoff reached the wrong session
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
When session start claimed the waiting handoff automatically, an unrelated session of another agent silently consumed it and cancel could not undo it; the fix offered only the handoff id and required an explicit accept.

## Sources
- notes/items/gh-akitaonrails-ai-memory.md: production report in a shared-memory tool's design notes; one project, no counts
- sources/repos/akitaonrails__ai-memory.md: design note; the claim was single-use and could not be undone, and offer mode shipped as the fix

## History
- 2026-11-16 b31: created from ai-memory
- 2026-11-17 b111: Sources line from the ai-memory repo study; statement unchanged
