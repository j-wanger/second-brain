---
name: A test reported with two statuses goes to an error bucket
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When the test-result parser sees one test id reported with two statuses, it puts the test in an error bucket instead of scoring either status.

## Sources
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench parser guard

## History
- 2026-11-16 b13: created from LoopsBench
