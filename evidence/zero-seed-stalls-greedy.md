---
name: Strict-improvement search stalls when the seed scores zero
kind: finding
attached_to:
  - {to: search-on-denser-proxy, as: evidence+}
---
When the seed scored zero, strict-improvement greedy search kept rewriting the seed without progress (one task).

## Sources
- notes/items/arxiv-org-abs-2610-41157.md: the Banking77 stall

## History
- 2026-11-16 b19: created from the lineage-versus-feedback factorial
