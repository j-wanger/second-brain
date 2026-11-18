---
name: "Show the agent only the next queued item"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Show the agent only the next item in its work queue and the exact command to resolve it, never the whole backlog.

## Sources
- notes/items/gh-peteromallet-desloppify.md: next / fix / resolve loop; proposed by the note as an untested variant

## History
- 2026-11-16 b69: created from Desloppify
- 2026-11-18 b149: Sources line from the Desloppify repo study
- 2026-11-18 f-b149: verifier b149 (log 19893): the b69 Desloppify note already cites the next/fix/resolve loop; the earlier note on the same repository already holds this on the item, so one repository was cited twice; peteromallet__desloppify line removed; statement unchanged
