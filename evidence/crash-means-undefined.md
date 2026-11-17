---
name: Count a crashing test as undefined, not pass or fail
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a generated test crashes on a candidate program, treat it as a precondition violation and leave it out of ranking, instead of counting it as a pass or a fail.

## Sources
- notes/items/arxiv-org-abs-2404-10100.md: execution.py

## History
- 2026-11-16 b49: created from TiCoder
