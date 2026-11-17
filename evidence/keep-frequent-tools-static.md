---
name: Keep only frequent and flow-critical tools static
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Keep in static context only the high-frequency tools (read, search, edit, shell) and those a product flow needs; offload the rest to on-demand discovery.

## Sources
- notes/items/cursor-com-blog-dynamic-context-discovery.md: Cursor's sequel post; ask_question also stayed static after hallucinated calls

## History
- 2026-11-16 b59: created from Cursor's dynamic context discovery post
