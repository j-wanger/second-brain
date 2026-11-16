---
name: Probe network isolation with a real connection
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Test network isolation with a real outbound connection, not only a name lookup: a DNS filter can miss cached name resolution, so a blocked lookup does not prove a blocked connection.

## Sources
- notes/items/openai-com-index-building-codex-windows-sandbox.md: from a code comment in the Codex Windows sandbox that cache filters failed validation; the note's inference, unmeasured

## History
- 2026-11-16 b25: created from the Codex Windows sandbox post
