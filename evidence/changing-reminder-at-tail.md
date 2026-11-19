---
name: Append a changing reminder to the last tool result
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Put a changing reminder, such as a count, at the end of the last tool result, so only the final message changes and the cached prompt prefix survives.

## Sources
- notes/items/gh-championswimmer-pi-context-prune.md: src/reminder.ts appends a pruner-note count

## History
- 2026-11-16 b59: created from pi-context-prune
- 2026-11-17 b118: Sources line from the pi-context-prune repo study; statement unchanged
- 2026-11-17 f-b118: pi-context-prune repo Sources line removed (verifier b118: the b59 line already cites the same reminder.ts)
- 2026-11-19 b169: moved from keep-loaded-context-small to stable-prefix-for-cache (consolidation): only the last message changes so the cached prefix stays stable
