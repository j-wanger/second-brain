---
name: "Re-check new tests in the next round, not one by one"
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Do not re-check each newly added test straight away; grade them together in the next round, avoiding the up to 7.29x token cost reported for per-test re-checking.

## Sources
- notes/items/arxiv-org-abs-2602-08146.md: Sec 3.5, enhance_testcase.py

## History
- 2026-11-16 b55: created, from the AdverTest paper note
