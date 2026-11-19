---
name: Merge configuration winners were about as large as seed noise
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
  - {to: small-gaps-need-intervals, as: evidence+}
---
Across nine merge configurations, every model-dataset pair had one beating no-merge and six different ones won somewhere; but no-merge seed variance alone was 0.2 to 5.1 pp, about most effects' size, and large drops did not reproduce.

## Sources
- notes/items/arxiv-org-abs-2610-34027.md: sections 4 and 5, Table 3; two models, five QA datasets, one budget per cell, course project

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; merge configurations against no merge, not search with and without an archive; it stays on many-comparisons-inflate-the-best and small-gaps-need-intervals)
