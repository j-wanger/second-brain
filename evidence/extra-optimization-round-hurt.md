---
name: An extra prompt-optimization round lowered accuracy
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
In a compression-prompt optimizer, one failure-fixing round plus one shortening round worked best; an extra failure-fixing round after the shortening round lowered accuracy.

## Sources
- notes/items/arxiv-org-abs-2510-00615.md: ACON Appendix C, Table 14

## History
- 2026-11-16 b29: created from ACON
