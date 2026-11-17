---
name: Sub-agents pay only when the work separates
aliases: [dynamic concurrency, sub-agent fan-out, when to spawn sub-agents, fold subagents into the main loop]
kind: tradeoff
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: missing-information, role: also}
relations:
  - {to: single-writer-agents, type: overlaps, why: "shared: parallel workers on one task conflict and overwrite; differs: this weighs when a split is worth its cost at all, including read-only and checking work"}
  - {to: cost-beside-accuracy, type: supports, why: "fan-out raises token cost and runtime, so a gain must be read against that cost"}
---
A sub-agent pays only when the work separates: large reads the caller does not need, complementary parts with clear owners, alternative attempts with selection, or independent checking. Otherwise handoffs lose context, and fan-out raises cost and lowers success.

## Implementations
- notes/items/arxiv-org-abs-2610-10263.md: three coding agents spawning sub-agents at will, against the same agents forced sequential; the benefit cases named are complementary parts with clear owners, alternative attempts with selection, independent validation
- notes/items/arxiv-org-abs-2610-10263.md: a guessed two-hour sub-agent timeout sat inside a 40-minute overall budget (the case to avoid)
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: one loop with skills for procedure and tools for hard limits often beats a router over specialist subagents: handoffs lost context, prompts piled up conflicting rules, evals covered parts (unmeasured)
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: an audit rubric keeps a separate context only for large unneeded reads, parallel or blind independent work, or measured tool confusion; an owner, persona, long prompt or fixed steps do not earn one
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: one customer ran about 2x faster after folding subagents into one loop (vendor claim, no quality or cost numbers)
- notes/items/cursor-com-blog-scaling-agents.md: with optimistic concurrency and no owner, peer agents took small safe changes and avoided hard tasks (the case to avoid, anecdotal)

## History
- 2026-11-16 b43: created from the dynamic-concurrency study; no idea covered when splitting work across sub-agents is worth it; hub proposal work-split-across-agents written
- 2026-11-16 b43: refined with the fold-subagents post; statement widened from parallel sub-agents to any sub-agent context and the handoff cost added (unsigned, minimal rewording); folded-subagent-fewer-calls attached
- 2026-11-16 b43: refined with Cursor's scaling-agents post; statement unchanged
