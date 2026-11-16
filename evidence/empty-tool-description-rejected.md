---
name: Empty tool descriptions were rejected by some gateways
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
Cutting tool descriptions to nothing broke on some API gateways, which rejected empty descriptions; a one-character placeholder had to be restored. Trimming tool schemas needs a real call through each provider.

## Sources
- notes/items/gh-alexparamonov-pi-subagents-lite.md: CHANGELOG 1.14.0; no count of affected gateways

## History
- 2026-11-16 b36: created from pi-subagents-lite
