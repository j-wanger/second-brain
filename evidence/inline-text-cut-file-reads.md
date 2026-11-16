---
name: Returning source lines with each hit cut file reads fivefold
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
Adding two lines of source context around each reference hit, instead of bare locations, cut file reads from 15.2 to 3.2 per episode.

## Sources
- notes/items/arxiv-org-abs-2608-13568.md: arm F; small N, token figures unreliable

## History
- 2026-11-16 b30: created from the LSP-versus-grep study
