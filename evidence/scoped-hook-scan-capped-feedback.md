---
name: An in-loop hook scans touched files only and caps its feedback
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A scan hook that runs inside the agent loop checks only touched files, with formatters, linters, audits and typecheck off, and caps the feedback it returns at 20 findings.

## Sources
- notes/items/gh-scanaislop-aislop.md: src/hooks/io/scoped-scan.ts

## History
- 2026-11-16 b38: created from aislop
