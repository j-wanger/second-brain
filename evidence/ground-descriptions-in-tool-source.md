---
name: Ground rewritten tool descriptions in the tool's source code
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Extract each tool's implementation and paste it into the prompt that rewrites its description, to ground claims about behaviour, parameters, return values, side effects and limits; where the code is ambiguous, prefer conservative wording and invent nothing.

## Sources
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: optimize_tool_descriptions.py and mcp_tool_source_parser_v3.py (Python, JavaScript or TypeScript, Go)

## History
- 2026-11-17 b103: created from the tool-description replication package
