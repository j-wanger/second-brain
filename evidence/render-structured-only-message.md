---
name: Test the renderer with a message whose action is only in a structured field
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Render a message whose action sits only in a structured field (empty text, tool calls set), then check name, arguments and position against the source.

## Sources
- notes/items/arxiv-org-abs-2611-02676.md: Table I, obligation 1

## History
- 2026-11-16 b19: created from the judge input-assurance paper
