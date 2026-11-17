---
name: Programmatic tool calling cut tokens and raised a vendor eval's accuracy
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Calling tools from model-written code cut tokens from 43,588 to 27,297 (37%) and raised GAIA accuracy from 46.5% to 51.2%, on Claude models in internal evals with no public harness.

## Sources
- notes/items/anthropic-com-research-code-execution-with-mcp.md: the advanced-tool-use post's numbers as reported in the note; the post's single worked example (150,000 to 2,000 tokens) is not a benchmark

## History
- 2026-11-17 b80: created from the code-execution-with-MCP note
