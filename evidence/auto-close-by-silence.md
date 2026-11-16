---
name: Close a flake record only after improbable silence
aliases: [watchflakes auto-close, reopen only after close]
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Auto-close only records the tool itself opened, when (span/(span+silence))^(n-1) < 0.01, the quiet is longer than any past gap and 20 builds passed since the last flake. Reopen only for a failure dated after the close.

## Sources
- notes/items/go-dev-wiki-watchflakes.md: Go's watchflakes close.go, new in 2026; a 90-day cap closes sparse cases

## History
- 2026-11-16 b8: created from Go's watchflakes
