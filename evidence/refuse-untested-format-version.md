---
name: "Refuse input from an untested format version unless forced, and mark it"
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Raise an error on trace input from a format or instrumentation version the reader was never tested on, unless the caller forces it; a forced read marks the record as untested.

## Sources
- notes/items/gh-yzhao062-agentpile.md: OTLP and capture readers, allow_untested_version and dialect_tested false

## History
- 2026-11-17 b69: created from agentpile
