---
name: Keep what is loaded every turn small
aliases: [loaded-context budget]
kind: principle
parent: null
hubs:
  - {hub: context-window-limits, edge: used_for, part: "how much sits in the prompt on every turn", conditions: "when history fits the window, full context can still be more accurate (see memory-trades-accuracy-for-cost)", evidence: "see children", cost: "what is left out must be fetched or is lost"}
  - {hub: agent-memory, edge: used_for, part: "how much memory is put in context by default", conditions: null, evidence: "see children", cost: null}
relations:
  - {to: memory-trades-accuracy-for-cost, type: contrasts, why: "loading everything is often more accurate when it fits; the case for small is cost and error spread"}
---
Whatever is loaded into context on every turn stays small. It costs tokens every time, and its errors spread to everything the agent does.

## Implementations
- child: small-always-loaded-layer (across sessions: an index and pointers, content on request)
- child: bounded-recent-memory (across retries: only the latest few lessons)
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros fixed self-review context overflow with a bounded review pack ranked by import-graph centrality (unmeasured)

## History
- 2026-11-15 s1: created as the unstated shared idea of small-always-loaded-layer and bounded-recent-memory (their overlaps relation named it: "what is loaded every turn stays small because of context cost")
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; a budget applied to task context, not only memory
