---
name: Empty tool descriptions were rejected by some gateways
kind: finding
attached_to:
  - {to: learn-provider-limits-from-responses, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence-}
---
Cutting tool descriptions to nothing broke on some API gateways, which rejected empty descriptions; a one-character placeholder had to be restored. Trimming tool schemas needs a real call through each provider.

## Sources
- notes/items/gh-alexparamonov-pi-subagents-lite.md: CHANGELOG 1.14.0; no count of affected gateways

## History
- 2026-11-16 b36: created from pi-subagents-lite
- 2026-11-19 b169: moved from keep-loaded-context-small to learn-provider-limits-from-responses (consolidation): some gateways refused what the schema allows (empty descriptions), found only from responses; not a standing-size comparison
- 2026-11-19 f-b169: verifier b169 (log 22703): restored to keep-loaded-context-small (evidence-), kept on learn-provider-limits-from-responses: tool definitions are always-loaded content and gateways refusing empty descriptions limit how far they can be shrunk
