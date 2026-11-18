---
name: Append a changing reminder to the last tool result
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Put a changing reminder, such as a count, at the end of the last tool result, so only the final message changes and the cached prompt prefix survives.

## Sources
- notes/items/gh-championswimmer-pi-context-prune.md: src/reminder.ts appends a pruner-note count
- sources/repos/championswimmer__pi-context-prune.md: reminder.ts also keeps user, assistant and tool-result roles alternating, which some providers require

## History
- 2026-11-16 b59: created from pi-context-prune
- 2026-11-17 b118: Sources line from the pi-context-prune repo study; statement unchanged
