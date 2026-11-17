---
name: "Test agents say Pass when they see no evidence"
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Computer-use test agents showed a default-correctness bias: when they saw no evidence either way, they reported the item as Pass.

## Sources
- notes/items/arxiv-org-abs-2603-25226.md: section 4; no count given

## History
- 2026-11-16 b55: created, from the WebTestBench paper note
