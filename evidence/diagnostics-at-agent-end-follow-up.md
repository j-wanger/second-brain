---
name: Return compiler diagnostics as one follow-up turn at agent end
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When the agent finishes, collect compiler diagnostics for the files it wrote or edited and send them back as one follow-up turn, not a tool error; skip runs that were aborted, errored, not idle or have pending messages.

## Sources
- notes/items/gh-prateekmedia-pi-hooks.md: pi-hooks' LSP hook default mode; it has no loop cap and its timeout reads as clean (both cases to avoid)

## History
- 2026-11-16 b46: created from pi-hooks
