---
name: Collapse repeated runs in tool output but keep its tail
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Replace repeated runs of 20 or more lines (1500+ characters) in a tool result with pointers, but never replace the last 2000 characters, where errors and verdicts usually sit.

## Sources
- sources/repos/DevMortimer__pi-warden.md: src/dedupe.ts

## History
- 2026-11-17 b91: created from the pi-warden repository
