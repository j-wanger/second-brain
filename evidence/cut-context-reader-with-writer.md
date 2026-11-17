---
name: When cutting a feature that writes context, cut its reader too
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
When removing a feature that writes context, remove in the same change the reader that injects its output, and leave the data as plain files or give a one-command export.

## Sources
- notes/items/forum-cursor-com-t-are-my-memories-gone-144057.md: inferred by the note from one product's failure; unmeasured

## History
- 2026-11-16 b64: created from the Cursor forum thread on removed Memories
