---
name: An embedding shortlist recovered tool routing at scale
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Routing over an embedding top-20 shortlist regained 10 to 11 F1 points at full scale (10 to 17 on production traffic), reaching 93% recall at 3.4% of the catalog; BM25 and base e5 shortlists did worse than none.

## Sources
- notes/items/arxiv-org-abs-2606-17519.md: section 5; F1 plateaus at k of 10 or more; only text-embedding-3-large helped

## History
- 2026-11-17 b81: created from the enterprise tool-routing scaling paper
