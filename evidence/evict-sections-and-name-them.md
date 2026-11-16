---
name: Over a byte cap, evict the largest sections and say which
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Compose the agent's context into one flat file per spawn. Over a byte cap, evict the largest droppable sections and append a note naming them; mark core sections, such as the persona, never droppable.

## Sources
- notes/items/gh-nanocoai-nanoclaw.md: project-doc-compose.ts; unmeasured

## History
- 2026-11-16 b22: created from a personal chat-agent repo
