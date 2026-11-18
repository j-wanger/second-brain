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

## History
- 2026-11-17 b69: created from Invariant Labs' MCP security post
- 2026-11-17 b132: Sources line added from the mcp-injection-experiments repository
- 2026-11-18 f-b132: invariantlabs-ai__mcp-injection-experiments line removed (verifier b132, log 18300): the same demo file is cited twice as two sources
