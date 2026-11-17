---
name: Tool routing falls as the catalog grows
kind: finding
attached_to:
  - {to: consolidate-tools-by-task, as: evidence+}
---
Flat routing over a catalog grown from 51 to 584 tools fell from 58.2% to 42.1% F1 on implicit queries, mostly through recall (55% to 37%), with an elbow at 40 to 60 agents on three models.

## Sources
- notes/items/arxiv-org-abs-2606-17519.md: section 4; synthetic GPT-4o queries; explicit queries stayed above 90% F1; the authors call the threshold catalog-specific

## History
- 2026-11-17 b81: created from the enterprise tool-routing scaling paper
