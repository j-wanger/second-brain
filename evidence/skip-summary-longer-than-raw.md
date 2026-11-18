---
name: Skip a prune when the summary is longer than the raw text
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Skip replacing raw text with a summary when the summary is longer than the text it would replace, and still advance a frontier so the same range is not retried forever.

## Sources
- notes/items/gh-championswimmer-pi-context-prune.md: index.ts size guard and src/frontier.ts
- sources/repos/championswimmer__pi-context-prune.md: the deeper repo study; the frontier does not advance on operational failures

## History
- 2026-11-16 b59: created from pi-context-prune
- 2026-11-17 b118: Sources line from the pi-context-prune repo study; statement unchanged
