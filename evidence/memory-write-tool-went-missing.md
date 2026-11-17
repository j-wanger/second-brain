---
name: A memory write made as a model tool call kept going missing
kind: finding
attached_to:
  - {to: durable-writes-run-by-the-harness, as: evidence+}
---
A product's memory write path was a model tool call; staff called the tool going missing a known recurring issue, more common with one model after plan mode.

## Sources
- notes/items/forum-cursor-com-t-are-my-memories-gone-144057.md: staff statement, no rates; the alternative, a command the harness runs, is inferred by the note

## History
- 2026-11-16 b64: created from the Cursor forum thread on removed Memories
- 2026-11-17 f-b64: moved from deterministic-baseline-first to the new idea durable-writes-run-by-the-harness (verifier b64, log 9938): a tool going missing is a harness availability fault, not model judgment doing a step code could do
