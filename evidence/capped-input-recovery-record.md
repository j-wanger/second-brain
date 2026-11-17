---
name: Rebuild context from capped owner inputs, saying progress is not preserved
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
At rollover, write a record whose preamble says it preserves inputs, not progress; anchor the first and latest owner input and latest entry, cap excerpts (4,000 chars per record, 1,500 per tool result), keep calls paired with results.

## Sources
- notes/items/gh-fitchmultz-pi-posthorse.md: Posthorse src/recovery.ts and src/retention.ts

## History
- 2026-11-17 b75: created from Posthorse
