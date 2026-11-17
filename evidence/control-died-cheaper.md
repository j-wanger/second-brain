---
name: The control looked cheaper because it died at the context limit
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
At tight windows the improved harness spent more model work than the control, because the control run simply died at the context limit.

## Sources
- notes/items/arxiv-org-abs-2608-26218.md: Section 5

## History
- 2026-11-16 b54: created from Same Model, Different Harness
