---
name: "Test agents split into aggressive and conservative, even with the answer list"
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Models split into aggressive testers with high recall and low precision and conservative ones with the reverse, and the split persisted when given the gold checklist, so one F1 hides two different failure profiles.

## Sources
- notes/items/arxiv-org-abs-2603-25226.md: section 4

## History
- 2026-11-16 b55: created, from the WebTestBench paper note
