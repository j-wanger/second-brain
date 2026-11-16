---
name: Parse the answer strictly; the error carries the session to resume
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
When the answer arrives as tagged text, take the last matching tag and validate it strictly against a schema with no tolerant parsing; on failure, throw an error carrying the session id so the caller can resume with feedback.

## Sources
- notes/items/gh-mattpocock-sandcastle.md: Sandcastle's Output.object, ADR 0010; unmeasured

## History
- 2026-11-16 b22: created from Sandcastle
