---
name: Over-specified tests were the most common bad tests in SWE-bench-style data
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In SWE-bench-style datasets the most common bad tests were over-specified, typically asserting an exact error or warning string the issue never gave, so a valid fix can fail them.

## Sources
- notes/items/arxiv-org-abs-2610-39417.md: ExLabel paper, section 7.1

## History
- 2026-11-17 b75: created from ExLabel
