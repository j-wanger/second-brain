---
name: A tool update silently dropped most of an agent's imported context
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
An agent CLI update put imports from outside the project behind an approval a headless container cannot give, and eight of nine context sections silently stopped arriving.

## Sources
- notes/items/gh-nanocoai-nanoclaw.md: one observed incident; the fix composes one flat file per spawn, and a test fails if any import line returns

## History
- 2026-11-16 b22: created from a personal chat-agent repo
