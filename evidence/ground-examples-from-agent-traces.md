---
name: "Extract tool examples and limits from agent run traces"
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Ground a tool's examples and limitations by running generated tasks through an agent and having a separate model extract them from the trace.

## Sources
- notes/items/arxiv-org-abs-2602-14878.md: Sec 4.4, optimize_tool_descriptions.py

## History
- 2026-11-16 b55: created, from the MCP tool-description smells note
