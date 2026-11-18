---
name: Defer tool definitions and let the agent search for them
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep deferred tool definitions out of the prefix and let the agent search them by name and description; keep the 3-5 most-used tools loaded, list tool categories in the system prompt, and skip this under 10 tools or 10K tokens.

## Sources
- notes/items/anthropic-com-engineering-advanced-tool-use.md: defer_loading with regex or BM25 search; references expand inline so the cached prefix does not change
- sources/repos/BerriAI__litellm.md: mcp_server/tool_search.py; search, schema and call meta-tools, search by description returning opaque IDs, configured core tools ahead of ranked hits; keyword fallback without an embedding model
- notes/items/anthropic-com-research-code-execution-with-mcp.md: each MCP server a folder and each tool a file the agent lists and reads on demand; search_tools takes a detail level (name, name and description, full schema); with about eight tools the saving is near zero (inferred)
- sources/repos/DeusData__codebase-memory-mcp.md: an MCP server loads only its three discovery tools upfront, about 4.6K characters, so the agent sees them beside built-in search

## History
- 2026-11-16 b61: created from Anthropic's advanced tool use post
- 2026-11-17 b80: Sources line from the code-execution-with-MCP post
- 2026-11-17 b91: Sources line added, from the codebase-memory-mcp repository
- 2026-11-17 f-b89: verifier b89 (log 13317): Sources line from litellm's tool-search meta-tools, which b89 had filed as the rival technique tool-search-meta-tools; that file removed
- 2026-11-18 f-b137: stray blank line after the Sources heading removed (left unlogged by b137, verifier b137 log 18808)
