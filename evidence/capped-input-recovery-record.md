---
name: Rebuild context from capped owner inputs, saying progress is not preserved
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
At rollover, write a record whose preamble says it preserves inputs, not progress; anchor the first and latest owner input and latest entry, cap excerpts (4,000 chars per record, 1,500 per tool result), keep calls paired with results.

## Sources
- notes/items/gh-fitchmultz-pi-posthorse.md: Posthorse src/recovery.ts and src/retention.ts
- sources/repos/fitchmultz__pi-posthorse.md: the record quotes owner requests and tool results as excerpts of up to 1,500 characters with entry ids to recover the rest, and says it holds inputs, not progress

## History
- 2026-11-17 b75: created from Posthorse
- 2026-11-17 b125: Sources line added from the Posthorse repo study
