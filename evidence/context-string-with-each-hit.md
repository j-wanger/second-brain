---
name: Return a source context string with every hit
aliases: [context tree]
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
Attach a short context string for the hit's collection and folder to every search result, so the agent reading the hit sees what kind of source it comes from.

## Sources
- notes/items/gh-tobi-qmd.md: qmd's global, collection and folder-prefix context strings, called its key feature (unmeasured)
- sources/repos/tobi__qmd.md: src/store.ts: all matching global and path-prefix contexts are returned, shortest prefix first (unmeasured)

## History
- 2026-11-16 b8: created from qmd
- 2026-11-18 b160: Sources line from the qmd repo study; statement unchanged
