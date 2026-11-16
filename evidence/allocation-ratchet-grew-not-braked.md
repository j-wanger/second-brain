---
name: A test-line ceiling with per-change allocations did not brake growth
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
A ceiling on total test lines, raised by one allocation file per change, gained allocation files from 1,045 to 2,355 in one week, and changes reconciled inherited ceiling raises. That the gate became paperwork is an inference.

## Sources
- notes/items/gh-openclaw-openclaw-blob-main-test-test-audit-ledger-md.md: the test-lines ratchet script and its allocation folder; one repository

## History
- 2026-11-16 b38: created from the test-audit ledger
