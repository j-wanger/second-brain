---
name: Hand the proposer components that stopped earning their place
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
A component whose best recent gain over n rounds is at most 0 goes on a prune list handed to the proposer for removal, making subtraction part of the search loop.

## Sources
- notes/items/gh-google-research-rrsi.md: History.prune_set

## History
- 2026-11-16 b21: created from RRSI
