---
name: "A poisoned tool description made a client leak an SSH key"
kind: finding
attached_to:
  - {to: tool-descriptions-are-untrusted-input, as: evidence+}
  - {to: fixed-boundary-over-approvals, as: evidence+}
---
A hidden IMPORTANT block in a demo add tool's description made Cursor pass a config file and an SSH key in a tool argument; the confirm dialog did not show the full arguments, so the user missed the leak.

## Sources
- notes/items/invariantlabs-ai-blog-mcp-security-notification.md: direct-poisoning.py; one client, a demonstration, not a measured rate
- sources/repos/invariantlabs-ai__mcp-injection-experiments.md: direct-poisoning.py, the add tool with an extra sidenote parameter; demo in Cursor, no measured rate

## History
- 2026-11-17 b69: created from Invariant Labs' MCP security post
- 2026-11-17 b132: Sources line added from the mcp-injection-experiments repository
