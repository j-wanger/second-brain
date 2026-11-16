---
name: "Count static-analysis findings a commit introduces in touched files"
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Measure security regressions deterministically: count static-analysis findings present after a commit and absent before, limited to the files the change touched.

## Sources
- notes/items/arxiv-org-abs-2604-20779.md: Semgrep before and after each commit, touched files only

## History
- 2026-11-16 b42: created from SWE-chat
