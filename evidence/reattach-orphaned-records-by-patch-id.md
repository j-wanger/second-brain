---
name: Re-attach records orphaned by a rewrite by patch-id, copying not moving
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
When a rebase orphans records keyed to commits, match each orphan's patch-id against candidate commits, copy the record to the first match, keep the old one, and report unmatched records instead of deleting them.

## Sources
- notes/items/gh-re-cinq-shift-log.md: cmd/remap.go; squash merges unsupported, and per-commit process starts are costly; unmeasured

## History
- 2026-11-16 b47: created from the shift-log study
