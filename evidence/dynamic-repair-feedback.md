---
name: Short feedback for a repeated failure, full detail for a new one
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a patch still fails the original test, reply only that it still does not fix it; when a different test fails, send that test's name, line and error; on a compile error, send the compiler line.

## Sources
- notes/items/arxiv-org-abs-2304-00385.md: Section 3.2; fixed feedback strings in the reimplementation

## History
- 2026-11-16 b49: created from ChatRepair
