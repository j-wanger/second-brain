---
name: A viewer model returns line ranges; code slices the real file
kind: technique
attached_to:
  - {to: raw-value-summary-key, as: technique}
---
A small model gets the numbered file and a query and returns only line ranges; the tool slices the real text and marks omitted lines, so the viewer can drop code but never invent it.

## Sources
- notes/items/arxiv-org-abs-2604-26102.md: SWE-Edit llm_editor view (_view_file, _format_view_output); stateless GPT-5-mini call

## History
- 2026-11-16 b51: created from SWE-Edit
