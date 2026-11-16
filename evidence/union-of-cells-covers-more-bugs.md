---
name: The union of agent configurations found nearly every bug
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
The best single model and prompt cell found 86.8% of planted bugs, while the union of 16 cells found 99.5%, so different configurations find complementary bugs.

## Sources
- notes/items/arxiv-org-abs-2605-15229.md: PBT-Bench section 4

## History
- 2026-11-16 b26: created from PBT-Bench
- 2026-11-16 f-b26: moved from search-from-an-archive to union-of-checkers-catches-more (verifier b26, log 3341): the 16 cells are fixed model and prompt configurations writing tests, not variants in a search, so they bear on complementary checkers, not parent selection; statement unchanged
