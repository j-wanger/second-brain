---
name: Ledger every test before deleting any
aliases: [R F C D marks, missing evidence means no deletion]
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
A read-only pass marks every test: retain (names contract and bug), fix a vacuous assertion, consolidate (names the owner) or delete (names the remaining proof). Before deleting, record what the test detects and a validation command; no evidence, no deletion.

## Sources
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: the test-audit campaign ledger; one trial ledgered 329 declarations as 296 retain, 26 consolidate, 7 delete, so the method does not push deletion counts
- notes/items/docs-openclaw-ai-help-testing-writing-tests.md: each deletion candidate records callers, the stronger remaining proof, history and a validation command; dead-code checks follow each removal batch
- notes/items/gh-openclaw-openclaw-blob-main-test-test-audit-ledger-md.md: five recorded fields per deletion candidate and the R/F/C/D campaign marks, read at current main

## History
- 2026-11-16 b8: created from the test-audit skill
- 2026-11-16 b38: Sources line from the test-audit ledger
- 2026-11-16 b35: Sources line added from OpenClaw's test-writing guide
- 2026-11-16 m-b35: History blocks from two lanes joined after the union merge
