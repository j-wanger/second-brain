---
name: Tool search over thousands of tools missed plain requests
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence-}
---
Over 4,027 loaded tools on 25 tasks, regex tool search found the right tool in 14 of 25 and BM25 in 16 of 25; misses included plain actions such as sending a Gmail message.

## Sources
- notes/items/anthropic-com-engineering-advanced-tool-use.md: Arcade's outside check, retrieval only

## History
- 2026-11-16 b61: created from Anthropic's advanced tool use post
