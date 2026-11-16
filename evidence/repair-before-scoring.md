---
name: A variant that fails to run gets a few repair tries before it takes a scored slot
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
When a proposed variant raises an error or scores near zero, return the error to the proposer for up to 3 repair tries before the variant is scored into the archive.

## Sources
- notes/items/arxiv-org-abs-2408-08435.md: evaluate_forward_fn and debug_max in ADAS search.py

## History
- 2026-11-16 b41: created from the ADAS paper
