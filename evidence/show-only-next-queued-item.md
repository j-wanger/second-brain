---
name: "Show the agent only the next queued item"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Show the agent only the next item in its work queue and the exact command to resolve it, never the whole backlog.

## Sources
- notes/items/gh-peteromallet-desloppify.md: next / fix / resolve loop; proposed by the note as an untested variant
- sources/repos/peteromallet__desloppify.md: the skill tells the agent to run next and follow it, never interpret scan output; queue items are not closed just because a detector stopped reporting them

## History
- 2026-11-16 b69: created from Desloppify
- 2026-11-18 b149: Sources line from the Desloppify repo study
