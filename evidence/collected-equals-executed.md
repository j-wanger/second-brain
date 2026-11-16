---
name: Fail a test run whose executed tests differ from those collected
aliases: [test receipts, skips count as failures]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A test run fails if the collected test IDs differ from the executed IDs, and skips count as failures, so tests that silently did not run cannot pass.

## Sources
- notes/items/gh-dagoste-squadra.md: Squadra's parallel test runner writes a started-test journal and a receipt per worker

## History
- 2026-11-16 b8: created from Squadra
