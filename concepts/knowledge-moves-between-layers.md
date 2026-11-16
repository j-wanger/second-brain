---
name: Knowledge moves between layers, both ways
aliases: [memory paging, eviction with summary]
kind: principle
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "what to keep loaded vs archived", conditions: null, evidence: article, cost: null}
  - {hub: context-window-limits, edge: used_for, part: "evicting old context without losing it", conditions: null, evidence: "MemGPT nested KV retrieval held through 4 levels where GPT-4 alone hit 0% at 3", cost: "summary calls; agent must decide what to page"}
  - {hub: knowledge-wiki, edge: applies_to, part: "gap: no downward movement", conditions: null, evidence: article, cost: null}
relations: []
---
Knowledge moves up layers as it proves useful, and detail moves back down when it is no longer needed, leaving a link behind.

## Implementations
- Article: memory moves up and down
- knowledge-wiki: up only, with a review status per stage (gap: no downward move)
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT evicts old messages into a recursive summary, keeps originals in recall storage, pages them back by search
- notes/items/arxiv-org-abs-2508-00031.md: GCC keeps a roadmap, milestone summaries and a full step log on disk; the agent reads back at the resolution it needs (latest summary by default, log on request)
- notes/items/arxiv-org-abs-2512-13564.md: memory survey names multi-turn state folding as in-window working memory; GCC beat a folding baseline by 2 to 6 points, suggesting folding without a link back loses detail

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined with MemGPT; statement unchanged (the summary is the "link left behind")
- 2026-11-15 b2: refined with GCC; statement unchanged; its ablation puts most of the gain on keeping the detailed log and reading it back (69.1 to 75.3), i.e. on the link down, not the summary
- 2026-11-15 b2: refined with the memory survey; statement unchanged; state folding is the downward move without a link, the weaker variant
