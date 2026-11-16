---
name: An LLM reviewer's comments were resolved somewhat less than humans'
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Online, an LLM reviewer's comments had a 38.7% code resolution rate against 44.45% for human comments; pull requests it commented on had 31% lower median cycle time (14.35 h vs 20.73 h), a correlation only.

## Sources
- notes/items/arxiv-org-abs-2601-01129.md: RovoDev Code Reviewer; 38.7% is a 7-day rolling value, dates in the paper disagree; cycle time compares commented with uncommented PRs, no control

## History
- 2026-11-16 b32: created from RovoDev Code Reviewer
