---
name: Let the agent call tools from a script so only what it prints enters context
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Have the agent write a script, run in a sandbox, that calls tools, loops, filters and handles errors; intermediate results stay in the sandbox and the model sees only what the script prints. The sandbox needs resource limits and monitoring.

## Sources
- notes/items/anthropic-com-research-code-execution-with-mcp.md: tools wrapped as TypeScript files; a 10,000-row sheet reaches the model as 5 rows; the authors name the sandbox, limits and monitoring as a cost direct tool calls lack
- sources/repos/earendil-works__pi.md: codemode runs the model's script in QuickJS; only its output reaches the model, capped at 10000 tokens with the full text in a temp file

## History
- 2026-11-17 b80: created from the code-execution-with-MCP post
- 2026-11-17 b122: Sources line from the pi repo note
