---
name: "Extract tool examples and limits from agent run traces"
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Ground a tool's examples and limitations by running generated tasks through an agent and having a separate model extract them from the trace.

## Sources
- notes/items/arxiv-org-abs-2602-14878.md: Sec 4.4, optimize_tool_descriptions.py
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: discover_examples_limitations.py; tasks run hard-first to target edge cases, and every bullet must be backed by an observed call

## History
- 2026-11-16 b55: created, from the MCP tool-description smells note
- 2026-11-17 b103: Sources line from the tool-description replication package
