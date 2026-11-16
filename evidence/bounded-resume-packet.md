---
name: Build a bounded resume packet from structured state
aliases: [context brief, refuse instead of truncate]
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Build the resume packet (8,000 characters) from the structured registry, not from transcripts, and refuse instead of truncating when the required state does not fit.

## Sources
- notes/items/gh-dagoste-squadra.md: Squadra's context_brief script

## History
- 2026-11-16 b8: created from Squadra
