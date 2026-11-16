---
name: Building memory lost facts before any retrieval
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
Traced by human annotation, one memory system held no memory unit for 38% of the facts in its history, and another partly lost 27.6%.

## Sources
- notes/items/arxiv-org-abs-2610-34073.md: Sec. 4.2, Table 2, replay QA with only gold raw turns against only gold memory units

## History
- 2026-11-16 b40: created from Memory Tax
