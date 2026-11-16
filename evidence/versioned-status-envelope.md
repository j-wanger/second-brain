---
name: Return tool status as a versioned, schema-checked envelope
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
A tool returns its status as a versioned JSON envelope checked against a schema by the reader; an unknown version is rejected rather than read.

## Sources
- notes/items/gh-open-inspect-background-agents.md: packages/shared/src/child-status-tool.ts (a discriminated union); a test rejects version 2

## History
- 2026-11-16 b37: created from Open-Inspect background agents
