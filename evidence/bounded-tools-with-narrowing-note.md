---
name: Cap tool output and tell the model how to narrow
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Replace bash with bounded tools: reads cap at 500 lines, search at 100 matches and 10 s, and a capped result says it was capped and how to narrow the query.

## Sources
- notes/items/arxiv-org-abs-2608-09290.md: OpenCodeReview paper 3.3.2, internal/tool/code_search.go; unablated

## History
- 2026-11-16 b33: created from OpenCodeReview
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-output-states-its-limits (consolidation): capped result says it was capped and how to narrow
