---
name: Check by code that a reviewer answered every item
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Check a reviewer's structured answer for completeness: every hunk listed as examined with what changed and what could break, exactly one verdict per candidate finding, and no scanner finding left unresolved.

## Sources
- notes/items/gh-openqodex-openqodex.md: zod-validated answers in one pre-push reviewer; read, not run

## History
- 2026-11-16 b14: created from OpenQodex
