---
name: A harness's event stream left out what the model was actually sent
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Read in code, one harness's JSON event stream omitted the system prompt and instruction-file text, and tool definitions were in neither the stream nor the session file; only the request body recorded everything the model received.

## Sources
- notes/items/gh-balanov-uncut.md: the system message is appended with emit off in run.go; one harness, read from code

## History
- 2026-11-16 b20: created from UNCUT
