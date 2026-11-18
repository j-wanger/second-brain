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
- sources/repos/golang__build.md: the repo study: close.go closeAlpha 0.01, closeMinBuilds 20, and silence longer than any gap the issue survived, since a merged quiet season otherwise closes and reopens forever

## History
- 2026-11-16 b8: created from Go's watchflakes
- 2026-11-17 b128: Sources line from the Go build repo study
