---
name: Skip a prune when the summary is longer than the raw text
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Skip replacing raw text with a summary when the summary is longer than the text it would replace, and still advance a frontier so the same range is not retried forever.

## Sources
- notes/items/gh-championswimmer-pi-context-prune.md: index.ts size guard and src/frontier.ts

## History
- 2026-11-16 b59: created from pi-context-prune
- 2026-11-17 b118: Sources line from the pi-context-prune repo study; statement unchanged
- 2026-11-17 f-b118: pi-context-prune repo Sources line removed (verifier b118: the b59 line already cites the same guard and frontier)
