---
name: Check two tool-description smells with code
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Check tool descriptions deterministically for two smells that need no model: repeated tool names in one namespace, and a parameter or return value with no description.

## Sources
- notes/items/arxiv-org-abs-2602-18914.md: the note's reading of the taxonomy; no measured failure behind the check yet

## History
- 2026-11-17 b73: created from the MCP description-smells paper
