---
name: Append a changing reminder to the last tool result
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Put a changing reminder, such as a count, at the end of the last tool result, so only the final message changes and the cached prompt prefix survives.

## Sources
- notes/items/gh-championswimmer-pi-context-prune.md: src/reminder.ts appends a pruner-note count

## History
- 2026-11-16 b59: created from pi-context-prune
