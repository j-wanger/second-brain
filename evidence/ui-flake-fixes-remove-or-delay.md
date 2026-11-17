---
name: The commonest UI flaky-test fix removed or marked the test
kind: finding
attached_to:
  - {to: flaky-defect-sits-in-the-test, as: evidence+}
---
In 235 UI flaky tests, removing or marking the test was the largest fix bucket (75 by one reading); of the other fixes, 46% refactored test logic and 39.3% added or lengthened a delay or fixed an await.

## Sources
- notes/items/arxiv-org-abs-2103-02669.md: Table VI and Section VI; the 75 count is the note author's reading of the table

## History
- 2026-11-17 b76: created from the UI flaky tests study
