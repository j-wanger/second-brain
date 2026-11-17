---
name: Pick on-request elements by how often runs use them
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
From run traces, count how often each context element is read or used; rarely used elements become on-request candidates, keeping a one-line name stub at start.

## Sources
- notes/items/cursor-com-blog-dynamic-context-discovery.md: the note's own proposal from Cursor's keep rule, unmeasured

## History
- 2026-11-16 b59: created from Cursor's dynamic context discovery post
