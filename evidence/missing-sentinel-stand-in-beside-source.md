---
name: "Keep absent, null and empty apart; keep the source value beside any stand-in"
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
When normalizing records, keep absent, null and empty distinct with a sentinel; where the target schema demands a value the source lacked, store a stand-in with the source value beside it; keep unparseable arguments raw and marked.

## Sources
- notes/items/gh-yzhao062-agentpile.md: record.py MISSING sentinel, arguments_raw with arguments_state unparsed

## History
- 2026-11-17 b69: created from agentpile
