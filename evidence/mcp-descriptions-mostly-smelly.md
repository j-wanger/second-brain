---
name: "Almost all public tool descriptions lacked a needed part"
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Of 856 MCP tool descriptions from 103 servers, 97.1% had at least one smell: unstated limitations 89.8%, missing usage guidelines 89.3%, opaque parameters 84.3%, unclear purpose 56%.

## Sources
- notes/items/arxiv-org-abs-2602-14878.md: Sec 4.2-4.3
- sources/repos/codescene-oss__codescene-mcp-server.md: secondhand summary of the same study in a tool repo's docs: 97.1% with a smell, 56% unclear purpose

## History
- 2026-11-16 b55: created, from the MCP tool-description smells note
- 2026-11-17 b119: Sources line from the codescene-mcp-server repo study; statement unchanged
