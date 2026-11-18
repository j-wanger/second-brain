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
- 2026-11-18 b149: Sources line from the pi-hooks repo study
- 2026-11-18 f-b149: verifier b149 (log 19950): the b46 pi-hooks note already cites the LSP hook default mode; the earlier note on the same repository already holds this on the item, so one repository was cited twice; prateekmedia__pi-hooks line removed; statement unchanged
