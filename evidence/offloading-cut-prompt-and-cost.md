---
name: Offloading built-in tools and must-lists cut prompt tokens, but cost only 7%
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Offloading built-in tool descriptions cut their static tokens 60%, and replacing must-lists cut about 66% of the system prompt; all layers together cut user token cost 7%, with quality judged only by proxies.

## Sources
- notes/items/cursor-com-blog-dynamic-context-discovery.md: Cursor's sequel post; A/B proxies (tokens, cost, latency, tool-call errors, usage), not graded task success

## History
- 2026-11-16 b59: created from Cursor's dynamic context discovery post
