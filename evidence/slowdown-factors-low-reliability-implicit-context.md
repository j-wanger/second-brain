---
name: Low output reliability and missing repo context likely drove the slowdown
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Of 21 candidate factors, 5 likely contributed to the slowdown: over-optimism, high repo familiarity, large complex repos, low reliability (under 44% of generations accepted, about 9% of time cleaning output), and implicit repo context the AI lacked. Underpowered.

## Sources
- notes/items/arxiv-org-abs-2507-09089.md: METR RCT, Sec 3.3 and App C

## History
- 2026-11-16 b62: created, from METR's developer RCT
