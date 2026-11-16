---
name: Keep what is loaded every turn small
aliases: [loaded-context budget]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations: []
---
Whatever is loaded into context on every turn stays small. It costs tokens every time, and its errors spread to everything the agent does.

## Implementations
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros fixed self-review context overflow with a bounded review pack ranked by import-graph centrality (unmeasured)

## History
- 2026-11-15 s1: created as the unstated shared idea of small-always-loaded-layer and bounded-recent-memory (their overlaps relation named it: "what is loaded every turn stays small because of context cost")
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; a budget applied to task context, not only memory
- 2026-11-16 s2: hub review v2 applied (signed off): hub context-budget; relations to memory-trades-accuracy-for-cost dropped
